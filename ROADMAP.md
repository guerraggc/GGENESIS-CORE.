# GGENESIS Core Roadmap / Hoja de ruta de GGENESIS Core

[English](#english) | [Español](#español)

## English

This roadmap tracks work in this repository. A checked item means the corresponding files are present; it does not imply external adoption or production readiness.

### Current prototype

- [x] Publish the repository under the MIT License.
- [x] Document the current project scope and architecture.
- [x] Define and validate JSON module manifests, schema version 1.
- [x] Register, retrieve, list, and unregister manifests in process memory.
- [x] Provide a command-line manifest validator.
- [ ] Add automated tests and continuous integration.
- [ ] Publish a first tagged release after the API and checks are reviewed.

### Next steps

- [ ] Add tests for valid manifests, invalid fields, and registry behavior.
- [ ] Define compatibility rules before adding a second manifest schema version.
- [ ] Gather feedback from potential users before selecting persistent storage.
- [ ] Specify module lifecycle and execution boundaries before implementing them.

### Longer-term exploration

- [ ] Evaluate whether module discovery or messaging solves a demonstrated user need.
- [ ] Consider specialized modules only after each has a concrete use case and a separately documented implementation plan.
- [ ] Invite external contributors after the initial behavior and contribution process are easier to verify.

This roadmap is provisional. It should change as the prototype receives real feedback and evidence.

## Español

Esta hoja de ruta registra el trabajo de este repositorio. Una casilla marcada significa que los archivos correspondientes existen; no implica adopción externa ni preparación para producción.

### Prototipo actual

- [x] Publicar el repositorio con la licencia MIT.
- [x] Documentar el alcance y la arquitectura actuales.
- [x] Definir y validar manifiestos JSON de módulos, versión 1 del esquema.
- [x] Registrar, consultar, listar y quitar manifiestos en memoria.
- [x] Proporcionar un validador de manifiestos para la línea de comandos.
- [ ] Agregar pruebas automatizadas e integración continua.
- [ ] Publicar la primera versión etiquetada después de revisar la API y las comprobaciones.

### Próximos pasos

- [ ] Agregar pruebas para manifiestos válidos, campos inválidos y el comportamiento del registro.
- [ ] Definir reglas de compatibilidad antes de agregar una segunda versión del esquema.
- [ ] Recopilar comentarios de posibles usuarios antes de elegir almacenamiento persistente.
- [ ] Especificar el ciclo de vida y los límites de ejecución de los módulos antes de implementarlos.

### Exploración a largo plazo

- [ ] Evaluar si el descubrimiento o la mensajería entre módulos resuelven una necesidad demostrada.
- [ ] Considerar módulos especializados solo cuando cada uno tenga un caso de uso concreto y un plan de implementación documentado por separado.
- [ ] Invitar a colaboradores externos cuando sea más fácil verificar el comportamiento inicial y el proceso de contribución.

Esta hoja de ruta es provisional. Debe cambiar conforme el prototipo reciba comentarios reales y evidencia.