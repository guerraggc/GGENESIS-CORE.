# GGENESIS Core Roadmap

This roadmap tracks work in this repository. A checked item means the corresponding files are present; it does not imply external adoption or production readiness.

## Current prototype

- [x] Publish the repository under the MIT License.
- [x] Document the current project scope and architecture.
- [x] Define and validate JSON module manifests, schema version 1.
- [x] Register, retrieve, list, and unregister manifests in process memory.
- [x] Provide a command-line manifest validator.
- [ ] Add automated tests and continuous integration.
- [ ] Publish a first tagged release after the API and checks are reviewed.

## Next steps

- [ ] Add tests for valid manifests, invalid fields, and registry behavior.
- [ ] Define compatibility rules before adding a second manifest schema version.
- [ ] Gather feedback from potential users before selecting persistent storage.
- [ ] Specify module lifecycle and execution boundaries before implementing them.

## Longer-term exploration

- [ ] Evaluate whether module discovery or messaging solves a demonstrated user need.
- [ ] Consider specialized modules only after each has a concrete use case and a separately documented implementation plan.
- [ ] Invite external contributors after the initial behavior and contribution process are easier to verify.

This roadmap is provisional. It should change as the prototype receives real feedback and evidence.