"""Deterministic data diagnostics; no solver or energized/safety inference."""
from dataclasses import dataclass

from electrohome_schema import ProjectSnapshot


@dataclass(frozen=True, order=True)
class Diagnostic:
    code: str
    severity: str
    entity_id: str
    path: str
    message: str
    missing_inputs: tuple[str, ...] = ()


def validate_graph(project: ProjectSnapshot) -> tuple[Diagnostic, ...]:
    project = ProjectSnapshot.model_validate(project.model_dump(mode='python'))
    items: list[Diagnostic] = []

    def report(code, severity, entity_id, path, message, missing=()):
        items.append(Diagnostic(code, severity, entity_id, path, message, tuple(missing)))

    graph = project.graph
    nodes = {n.id: n for n in graph.nodes}
    definitions = {(d.id, d.version): d for d in project.definitions}
    degree = dict.fromkeys(nodes, 0)
    sources = [d for d in project.devices
               if definitions[(d.definition_id, d.definition_version)].kind == 'AC_SOURCE']
    if graph.phase != 'SINGLE_PHASE_AC':
        report('UNSUPPORTED_PHASE', 'WARNING', project.project_id, 'graph.phase',
               'Only single-phase AC is planned for the initial solver.')
    if not sources:
        report('NO_SOURCE', 'WARNING', project.project_id, 'devices', 'No source configured.')
    if len(sources) > 1:
        report('MULTIPLE_SOURCES', 'WARNING', project.project_id, 'devices',
               'Multiple sources are outside the initial solver scope.')
    edges = {}
    for cable in graph.cables:
        edge = tuple(sorted((cable.from_node_id, cable.to_node_id))) + (cable.role,)
        edges.setdefault(edge, []).append(cable.id)
    for cable in graph.cables:
        path = f'graph.cables/{cable.id}'
        edge = tuple(sorted((cable.from_node_id, cable.to_node_id))) + (cable.role,)
        if len(edges[edge]) > 1:
            report('PARALLEL_CABLE_REVIEW', 'WARNING', cable.id, path,
                   'Parallel physical conductors require review; no merging is performed.')
        for node_id in (cable.from_node_id, cable.to_node_id):
            degree[node_id] += 1
            role = nodes[node_id].role
            if 'UNASSIGNED' in (role, cable.role):
                report('UNKNOWN_CONDUCTOR_ROLE', 'WARNING', cable.id, path,
                       'Conductor role is not assigned.', (node_id,))
            elif role != cable.role:
                report('INCOMPATIBLE_CABLE_ROLE', 'ERROR', cable.id, path,
                       'Cable role differs from the referenced node role.', (node_id,))
        if cable.resistance_ohm is None:
            report('UNKNOWN_CABLE_RESISTANCE', 'WARNING', cable.id, path,
                   'Resistance is unknown; zero is not assumed.', ('resistance_ohm',))
    for device in project.devices:
        definition = definitions[(device.definition_id, device.definition_version)]
        path = f'devices/{device.id}'
        ports = {p.id: p for p in definition.ports}
        present = {t.port_id for t in device.terminals}
        missing = tuple(sorted(ports.keys() - present))
        if missing:
            report('MISSING_TERMINALS', 'WARNING', device.id, path, 'Ports have no terminal.', missing)
        for terminal in device.terminals:
            terminal_path = f'{path}/terminals/{terminal.id}'
            if terminal.node_id is None:
                report('DANGLING_TERMINAL', 'WARNING', terminal.id, terminal_path,
                       'Terminal has no node.', ('node_id',))
                continue
            degree[terminal.node_id] += 1
            a, b = ports[terminal.port_id].role, nodes[terminal.node_id].role
            if 'UNASSIGNED' in (a, b):
                report('UNKNOWN_TERMINAL_ROLE', 'WARNING', terminal.id, terminal_path,
                       'Port or node role is unassigned.')
            elif a != b:
                report('INCOMPATIBLE_TERMINAL_ROLE', 'ERROR', terminal.id, terminal_path,
                       'Port and node roles differ.')
        required = {'AC_SOURCE': ('voltage_v_rms', 'frequency_hz'),
                    'RESISTIVE_LOAD': ('resistance_ohm',)}.get(definition.kind, ())
        missing_parameters = tuple(k for k in required if getattr(device.parameters, k) is None)
        if missing_parameters:
            report('UNKNOWN_PARAMETERS', 'WARNING', device.id, path,
                   'Required electrical parameters are unknown.', missing_parameters)
        states = {'AC_SOURCE': ('ON', 'OFF'), 'RESISTIVE_LOAD': ('ON', 'OFF'),
                  'SWITCH': ('OPEN', 'CLOSED')}.get(definition.kind)
        if states is None:
            report('UNSUPPORTED_DEVICE', 'WARNING', device.id, path,
                   'No supported numerical device behavior is implemented.')
        elif device.state not in states:
            report('UNKNOWN_OR_UNSUPPORTED_STATE', 'WARNING', device.id, path,
                   'State has no defined behavior for this device kind.')
        if definition.kind in ('AC_SOURCE', 'RESISTIVE_LOAD'):
            roles = sorted(p.role for p in definition.ports)
            if roles != ['L', 'N']:
                report('UNSUPPORTED_PORT_LAYOUT', 'WARNING', device.id, path,
                       'Initial source/load contract expects one L and one N port.')
        if definition.kind == 'SWITCH' and (len(ports) != 2 or
                len({p.role for p in ports.values()}) != 1 or
                any(p.role in ('PE', 'UNASSIGNED') for p in ports.values())):
            report('UNSUPPORTED_PORT_LAYOUT', 'WARNING', device.id, path,
                   'Initial switch contract expects two ports of the same L or N role.')
    for node_id, count in degree.items():
        if count == 0:
            report('ISOLATED_NODE', 'INFO', node_id, f'graph.nodes/{node_id}',
                   'Node is unreferenced; no energized state is inferred.')
    return tuple(sorted(items))
