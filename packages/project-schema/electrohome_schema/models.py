"""Project schema v1. All measurements are SI; null electrical values are unknown."""
import hashlib
import json
from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

ID = Annotated[str, StringConstraints(pattern=r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')]
Name = Annotated[str, StringConstraints(min_length=1, max_length=200, strip_whitespace=True)]
Text = Annotated[str, StringConstraints(min_length=1, max_length=2000)]
UTC = Annotated[str, StringConstraints(pattern=r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z$')]
SHA256 = Annotated[str, StringConstraints(pattern=r'^[0-9a-f]{64}$')]
Finite = Annotated[float, Field(allow_inf_nan=False, ge=-1e9, le=1e9)]
Positive = Annotated[float, Field(allow_inf_nan=False, gt=0, le=1e9)]
Nonnegative = Annotated[float, Field(allow_inf_nan=False, ge=0, le=1e9)]
Version = Annotated[int, Field(ge=1, le=2147483647)]
Role = Literal['L', 'N', 'PE', 'UNASSIGNED']


class Contract(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True, allow_inf_nan=False,
                              revalidate_instances='always', frozen=True)


class Vec3(Contract):
    x: Finite
    y: Finite
    z: Finite


class Transform(Contract):
    position_m: Vec3
    rotation_rad: Vec3


class Dimensions(Contract):
    width_m: Positive
    depth_m: Positive
    height_m: Positive


class Wall(Contract):
    id: ID
    start_m: Vec3
    end_m: Vec3
    height_m: Positive
    thickness_m: Positive
    mesh_id: ID | None = None

    @model_validator(mode='after')
    def nonzero_wall(self):
        if self.start_m == self.end_m:
            raise ValueError('ZERO_LENGTH_WALL')
        return self


class Room(Contract):
    id: ID
    name: Name
    transform: Transform
    dimensions: Dimensions
    walls: Annotated[list[Wall], Field(max_length=1000)]
    mesh_id: ID | None = None


class Floor(Contract):
    id: ID
    name: Name
    elevation_m: Finite
    rooms: Annotated[list[Room], Field(max_length=100)]


class Building(Contract):
    id: ID
    name: Name
    transform: Transform
    floors: Annotated[list[Floor], Field(max_length=30)]


class Provenance(Contract):
    source: Text
    license: Text
    verified_status: Literal['SYNTHETIC_TRAINING_ONLY', 'UNVERIFIED', 'REVIEWED']
    reviewer: Name | None = None
    datasheet: Text | None = None

    @model_validator(mode='after')
    def reviewed_requires_evidence(self):
        if self.verified_status == 'REVIEWED' and not (self.reviewer and self.datasheet):
            raise ValueError('REVIEW_EVIDENCE_REQUIRED')
        return self


class Ratings(Contract):
    voltage_v_rms: Positive | None = None
    current_a_rms: Positive | None = None
    power_w: Nonnegative | None = None


class OperatingParameters(Contract):
    voltage_v_rms: Positive | None = None
    frequency_hz: Positive | None = None
    resistance_ohm: Positive | None = None


class PortDefinition(Contract):
    id: ID
    name: Name
    role: Role


class DeviceDefinition(Contract):
    id: ID
    version: Version
    name: Name
    kind: Literal['AC_SOURCE', 'RESISTIVE_LOAD', 'SWITCH', 'PROTECTION', 'UNSUPPORTED']
    manufacturer: Name | None = None
    model: Name | None = None
    sku: Name | None = None
    dimensions: Dimensions | None = None
    ratings: Ratings
    provenance: Provenance
    asset_hash: SHA256 | None = None
    ports: Annotated[list[PortDefinition], Field(min_length=1, max_length=32)]


class Terminal(Contract):
    id: ID
    port_id: ID
    node_id: ID | None = None


class DeviceInstance(Contract):
    id: ID
    definition_id: ID
    definition_version: Version
    room_id: ID | None = None
    transform: Transform
    parameters: OperatingParameters
    state: Literal['ON', 'OFF', 'OPEN', 'CLOSED', 'UNKNOWN', 'UNSUPPORTED']
    terminals: Annotated[list[Terminal], Field(max_length=32)]


class Node(Contract):
    id: ID
    role: Role


class Cable(Contract):
    id: ID
    from_node_id: ID
    to_node_id: ID
    role: Role
    length_m: Positive | None = None
    resistance_ohm: Nonnegative | None = None

    @model_validator(mode='after')
    def distinct_endpoints(self):
        if self.from_node_id == self.to_node_id:
            raise ValueError('SELF_LOOP_CABLE')
        return self


class Circuit(Contract):
    id: ID
    name: Name
    cable_ids: Annotated[list[ID], Field(max_length=10000)]
    protection_device_ids: Annotated[list[ID], Field(max_length=1000)]


class ElectricalGraph(Contract):
    phase: Literal['SINGLE_PHASE_AC', 'THREE_PHASE_AC', 'DC', 'UNKNOWN']
    nodes: Annotated[list[Node], Field(max_length=10000)]
    cables: Annotated[list[Cable], Field(max_length=10000)]
    circuits: Annotated[list[Circuit], Field(max_length=1000)]


class ProjectSnapshot(Contract):
    project_id: ID
    organization_id: ID
    name: Name
    schema_version: Literal['1.0.0']
    unit_system: Literal['SI']
    revision: Version
    created_at: UTC
    updated_at: UTC
    buildings: Annotated[list[Building], Field(max_length=10)]
    definitions: Annotated[list[DeviceDefinition], Field(max_length=1000)]
    devices: Annotated[list[DeviceInstance], Field(max_length=1000)]
    graph: ElectricalGraph

    @model_validator(mode='after')
    def integrity(self):
        created = datetime.fromisoformat(self.created_at.replace('Z', '+00:00'))
        updated = datetime.fromisoformat(self.updated_at.replace('Z', '+00:00'))
        if updated < created:
            raise ValueError('TIMESTAMP_ORDER')
        ids = {self.project_id, self.organization_id}
        if len(ids) != 2:
            raise ValueError('DUPLICATE_ID')

        def add(value):
            if value in ids:
                raise ValueError('DUPLICATE_ID')
            ids.add(value)
            if len(ids) > 50000:
                raise ValueError('ENTITY_LIMIT')

        rooms = set()
        for building in self.buildings:
            add(building.id)
            for floor in building.floors:
                add(floor.id)
                for room in floor.rooms:
                    add(room.id)
                    rooms.add(room.id)
                    for wall in room.walls:
                        add(wall.id)
        definitions = {}
        definition_ids = set()
        for definition in self.definitions:
            key = (definition.id, definition.version)
            if key in definitions:
                raise ValueError('DUPLICATE_DEFINITION_VERSION')
            if definition.id not in definition_ids:
                add(definition.id)
                definition_ids.add(definition.id)
            port_ids = [port.id for port in definition.ports]
            if len(set(port_ids)) != len(port_ids):
                raise ValueError('DUPLICATE_PORT_ID')
            definitions[key] = set(port_ids)
        nodes = {node.id for node in self.graph.nodes}
        for node in self.graph.nodes:
            add(node.id)
        devices = {}
        for device in self.devices:
            add(device.id)
            devices[device.id] = device
            ports = definitions.get((device.definition_id, device.definition_version))
            if ports is None:
                raise ValueError('UNKNOWN_DEFINITION_VERSION')
            if device.room_id is not None and device.room_id not in rooms:
                raise ValueError('UNKNOWN_ROOM_REFERENCE')
            used_ports = set()
            for terminal in device.terminals:
                add(terminal.id)
                if terminal.port_id not in ports:
                    raise ValueError('UNKNOWN_PORT_REFERENCE')
                if terminal.port_id in used_ports:
                    raise ValueError('DUPLICATE_INSTANCE_PORT')
                used_ports.add(terminal.port_id)
                if terminal.node_id is not None and terminal.node_id not in nodes:
                    raise ValueError('UNKNOWN_NODE_REFERENCE')
        cables = set()
        for cable in self.graph.cables:
            add(cable.id)
            cables.add(cable.id)
            if cable.from_node_id not in nodes or cable.to_node_id not in nodes:
                raise ValueError('UNKNOWN_NODE_REFERENCE')
        kinds = {(d.id, d.version): d.kind for d in self.definitions}
        for circuit in self.graph.circuits:
            add(circuit.id)
            if len(set(circuit.cable_ids)) != len(circuit.cable_ids):
                raise ValueError('DUPLICATE_CIRCUIT_CABLE')
            if not set(circuit.cable_ids) <= cables:
                raise ValueError('UNKNOWN_CABLE_REFERENCE')
            if len(set(circuit.protection_device_ids)) != len(circuit.protection_device_ids):
                raise ValueError('DUPLICATE_PROTECTION_REFERENCE')
            for device_id in circuit.protection_device_ids:
                device = devices.get(device_id)
                if device is None or kinds[(device.definition_id, device.definition_version)] != 'PROTECTION':
                    raise ValueError('INVALID_PROTECTION_REFERENCE')
        return self


# No older versions exist. Future migrations must be explicit and reviewed.
MIGRATIONS: dict[str, str] = {}
MAX_SNAPSHOT_BYTES = 1_048_576


def parse_snapshot(raw: bytes) -> ProjectSnapshot:
    """Bound the input; reject duplicate JSON keys and nonstandard numeric tokens."""
    if len(raw) > MAX_SNAPSHOT_BYTES:
        raise ValueError('PAYLOAD_TOO_LARGE')

    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('DUPLICATE_JSON_KEY')
            result[key] = value
        return result

    def invalid_number(_):
        raise ValueError('NONFINITE_NUMBER')

    try:
        value = json.loads(raw.decode('utf-8'), object_pairs_hook=pairs,
                           parse_constant=invalid_number)
    except RecursionError as exc:
        raise ValueError('JSON_NESTING_LIMIT') from exc
    # Reject invalid Unicode before model validation, consistently across Pydantic versions.
    def check_strings(item):
        if isinstance(item, str):
            if '\x00' in item:
                raise ValueError('INVALID_UNICODE_NUL')
            try:
                item.encode('utf-8')
            except UnicodeError as exc:
                raise ValueError('INVALID_UNICODE') from exc
        elif isinstance(item, dict):
            for key, child in item.items():
                check_strings(key)
                check_strings(child)
        elif isinstance(item, list):
            for child in item:
                check_strings(child)
    try:
        check_strings(value)
    except RecursionError as exc:
        raise ValueError('JSON_NESTING_LIMIT') from exc
    snapshot = ProjectSnapshot.model_validate(value)
    canonical_bytes(snapshot)  # also rejects invalid Unicode and oversized normalized data
    return snapshot


def canonical_bytes(snapshot: ProjectSnapshot) -> bytes:
    """Version-specific Python canonical form, not a cross-language JCS claim."""
    # Revalidate because frozen Pydantic objects can still contain mutable lists.
    snapshot = ProjectSnapshot.model_validate(snapshot.model_dump(mode='python'))

    def normalize(value):
        if isinstance(value, str) and '\x00' in value:
            raise ValueError('INVALID_UNICODE_NUL')
        if isinstance(value, float) and value == 0:
            return 0.0
        if isinstance(value, list):
            return [normalize(item) for item in value]
        if isinstance(value, dict):
            return {key: normalize(item) for key, item in value.items()}
        return value

    try:
        raw = json.dumps(normalize(snapshot.model_dump(mode='json')), sort_keys=True,
                         ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode('utf-8')
    except UnicodeError as exc:
        raise ValueError('INVALID_UNICODE') from exc
    if len(raw) > MAX_SNAPSHOT_BYTES:
        raise ValueError('PAYLOAD_TOO_LARGE')
    return raw


def snapshot_hash(snapshot: ProjectSnapshot) -> str:
    return hashlib.sha256(canonical_bytes(snapshot)).hexdigest()
