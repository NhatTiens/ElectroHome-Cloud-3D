# Electrical graph contract v1 (MP02A)
Source: SRC-T06-R04, SRC-P037, SRC-T07-R02–R04. Graph is an editable topology/data snapshot, **not** an energized network or safety check.

Definitions describe AC_SOURCE, RESISTIVE_LOAD, SWITCH, PROTECTION (metadata only) and UNSUPPORTED. Instances have separately configured state and operating parameters; terminals refer to scoped definition ports and optional physical node ID. Nodes and cable conductors have roles L/N/PE/UNASSIGNED. Cables link two distinct nodes, with optional physical length and resistance. Circuits reference cables and protection instances. Never connect PE to N implicitly; no PE return current, switching/energized inference or auto-connect. Parallel physical cables can be real; warn for review, never merge them. Direction is stored as from/to for identification, not current direction.

Schema reject: duplicate entity/terminal/definition-version/instance-port IDs, dangling references to nonexistent rooms/ports/nodes/cables/definitions, self-loop cable, wrong protection reference, unsupported schema version, invalid types. A null terminal node is legal draft data, not a nonexistent-node reference. Errors are Pydantic messages with stable custom reason tokens where implemented. HTTP error envelope not yet implemented for this domain.

Graph diagnostics (deterministically sorted by code/severity/entity/path/message/missing inputs):
| Codes | Meaning |
|---|---|
| INCOMPATIBLE_CABLE_ROLE, INCOMPATIBLE_TERMINAL_ROLE | Known role mismatch; ERROR, not automatically repaired |
| UNKNOWN_CONDUCTOR_ROLE, UNKNOWN_TERMINAL_ROLE | Role unassigned; WARNING |
| MISSING_TERMINALS, DANGLING_TERMINAL | Incomplete data; WARNING |
| UNKNOWN_PARAMETERS, UNKNOWN_CABLE_RESISTANCE | Missing explicit inputs; WARNING, no default R/U/Hz |
| NO_SOURCE, MULTIPLE_SOURCES, UNSUPPORTED_PHASE | Outside initial solver assumptions; WARNING |
| UNSUPPORTED_DEVICE, UNKNOWN_OR_UNSUPPORTED_STATE, UNSUPPORTED_PORT_LAYOUT | No supported behavior contract; WARNING |
| PARALLEL_CABLE_REVIEW | Duplicate physical endpoint/role combination, review distinct conductors; WARNING |
| ISOLATED_NODE | Unreferenced node; INFO |

AC source/load expected L,N ports; switch two equal L or N roles. ON/OFF and OPEN/CLOSED are configured labels only; no switching actuation. Unknown parameters/state remain unknown. Open circuits and loops are not structural errors. Island detection beyond isolated nodes, connectivity to source, cycle/singular analysis and solver-readiness logic are deferred to Graph Engine; empty diagnostics do not mean solvable, safe or energized. No current, voltage, power or protection results.
