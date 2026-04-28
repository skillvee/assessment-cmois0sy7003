# API Reference

## Anthropic Integration
El sistema utiliza el modelo `claude-3-5-sonnet` para tareas de razonamiento complejo y validación de datos. La latencia objetivo es < 2s para validaciones síncronas.

## Multi-Agent Dispatcher
Para que un nuevo agente o herramienta sea reconocido por el orquestador, debe estar decorado con `@dispatcher.register_validator` en `app/utils/dispatcher.py`.