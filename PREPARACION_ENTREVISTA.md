# 🎯 Guía de Preparación para la Entrevista

## Posición: Desarrollador Fullstack SR - Sistemas Industriales

---

## 📚 Conceptos Clave a Repasar

### 1. Máquinas de Estados Finitos (FSM)

#### Prepara esta explicación:
**Tu experiencia en Burako:**

> "En el proyecto Burako, implementé FSM complejas en Python para gestionar el flujo del juego. Por ejemplo, una partida tiene estados como: ESPERANDO_JUGADORES → EN_CURSO → TURNO_JUGADOR_1 → TURNO_JUGADOR_2 → EVALUANDO_JUGADA → FINALIZANDO → TERMINADA.
>
> Cada transición tiene condiciones específicas que validan si el cambio de estado es válido. Usé el patrón State para encapsular el comportamiento de cada estado y el patrón Strategy para las diferentes reglas de validación.
>
> Además, implementé una tabla de transiciones que funciona como un grafo dirigido, donde cada nodo es un estado y cada arista es una transición permitida con sus condiciones asociadas."

#### Código de ejemplo que puedes mencionar:

```python
from enum import Enum
from typing import Dict, Callable

class EstadoJuego(Enum):
    ESPERANDO_JUGADORES = "esperando_jugadores"
    EN_CURSO = "en_curso"
    TURNO_JUGADOR = "turno_jugador"
    EVALUANDO = "evaluando"
    TERMINADO = "terminado"

class MaquinaEstados:
    def __init__(self):
        self.estado_actual = EstadoJuego.ESPERANDO_JUGADORES
        self.transiciones = self._configurar_transiciones()
    
    def _configurar_transiciones(self) -> Dict:
        """Tabla de transiciones válidas"""
        return {
            EstadoJuego.ESPERANDO_JUGADORES: {
                EstadoJuego.EN_CURSO: self._validar_inicio
            },
            EstadoJuego.EN_CURSO: {
                EstadoJuego.TURNO_JUGADOR: self._validar_turno
            },
            EstadoJuego.TURNO_JUGADOR: {
                EstadoJuego.EVALUANDO: self._validar_jugada
            },
            EstadoJuego.EVALUANDO: {
                EstadoJuego.TURNO_JUGADOR: self._validar_siguiente_turno,
                EstadoJuego.TERMINADO: self._validar_fin
            }
        }
    
    def transicionar(self, nuevo_estado: EstadoJuego, contexto: dict):
        """Ejecuta transición si es válida"""
        if nuevo_estado not in self.transiciones[self.estado_actual]:
            raise ValueError(f"Transición inválida de {self.estado_actual} a {nuevo_estado}")
        
        validador = self.transiciones[self.estado_actual][nuevo_estado]
        if not validador(contexto):
            raise ValueError("Validación de transición fallida")
        
        self.estado_actual = nuevo_estado
```

---

### 2. Patrones de Diseño

#### Prepara ejemplos concretos:

**Factory Pattern:**
> "En el proyecto del GCBA, usé Factory para crear diferentes tipos de trámites (Inscripción, Consulta, Reclamo). Cada tipo tenía su propia lógica de validación y workflow, pero el factory proporcionaba una interfaz unificada para crearlos."

**Strategy Pattern:**
> "Para las reglas de negocio en Burako, implementé Strategy. Cada tipo de validación (validar_turno, validar_carta, validar_escalera) era una estrategia diferente que implementaba la misma interfaz. Esto permitió agregar nuevas reglas sin modificar código existente."

**Repository Pattern:**
> "En todos mis proyectos uso Repository para abstraer el acceso a datos. Por ejemplo, un `UserRepository` que encapsula todas las operaciones de BD relacionadas con usuarios. Esto facilita testing (mocks) y cambiar de BD sin tocar la lógica de negocio."

**Observer Pattern:**
> "En sistemas de tiempo real, implementé Observer para notificar cambios de estado. Cuando un jugador hace un movimiento, todos los observadores (otros jugadores, sistema de logs, estadísticas) reciben la notificación automáticamente."

---

### 3. Optimización de Consultas SQL

#### Prepara este caso de uso real:

**Problema:**
> "En Aprende BA, teníamos una consulta que listaba alumnos con sus calificaciones, asistencias y materias. Tomaba 8 segundos con 500k alumnos."

**Análisis:**
```sql
-- Consulta original (LENTA)
SELECT a.nombre, a.apellido, n.valor, m.nombre
FROM alumnos a
JOIN notas n ON a.id = n.alumno_id
JOIN materias m ON n.materia_id = m.id
WHERE a.activo = true
ORDER BY a.apellido;
```

**Problema identificado con EXPLAIN ANALYZE:**
- Seq Scan en tabla alumnos (sin índice en `activo`)
- Nested Loop costoso en el JOIN
- Sin índice compuesto para la ordenación

**Solución:**
```sql
-- 1. Crear índice compuesto
CREATE INDEX idx_alumnos_activo_apellido ON alumnos(activo, apellido) 
WHERE activo = true;

-- 2. Crear índices en foreign keys
CREATE INDEX idx_notas_alumno_materia ON notas(alumno_id, materia_id);

-- 3. Reestructurar query con CTE
WITH alumnos_activos AS (
    SELECT id, nombre, apellido
    FROM alumnos
    WHERE activo = true
)
SELECT a.nombre, a.apellido, n.valor, m.nombre
FROM alumnos_activos a
JOIN notas n ON a.id = n.alumno_id
JOIN materias m ON n.materia_id = m.id
ORDER BY a.apellido;
```

**Resultado:** Tiempo reducido de 8s a 1.2s (mejora del 85%)

---

### 4. Conectores entre Sistemas

#### Ejemplo concreto que puedes explicar:

**Escenario:**
> "En el GCBA necesitábamos conectar el sistema de inscripciones con el sistema de pagos (legacy) que usaba XML y el sistema de notificaciones que esperaba JSON."

**Arquitectura del conector:**

```python
from abc import ABC, abstractmethod
from typing import Any, Dict
import json
import xml.etree.ElementTree as ET

class ConectorSistema(ABC):
    """Interfaz base para conectores"""
    
    @abstractmethod
    def extraer_datos(self, fuente: Any) -> Dict:
        """Extrae datos del sistema origen"""
        pass
    
    @abstractmethod
    def transformar_datos(self, datos: Dict) -> Dict:
        """Transforma al formato destino"""
        pass
    
    @abstractmethod
    def cargar_datos(self, datos: Dict) -> bool:
        """Carga datos en sistema destino"""
        pass

class ConectorPagosLegacy(ConectorSistema):
    """Conector para sistema de pagos XML"""
    
    def extraer_datos(self, xml_string: str) -> Dict:
        """Parsea XML y convierte a dict"""
        root = ET.fromstring(xml_string)
        return {
            'id_pago': root.find('idPago').text,
            'monto': float(root.find('monto').text),
            'estado': root.find('estado').text,
            'fecha': root.find('fecha').text
        }
    
    def transformar_datos(self, datos: Dict) -> Dict:
        """Transforma a formato interno"""
        return {
            'payment_id': datos['id_pago'],
            'amount': datos['monto'],
            'status': self._mapear_estado(datos['estado']),
            'timestamp': self._parsear_fecha(datos['fecha'])
        }
    
    def cargar_datos(self, datos: Dict) -> bool:
        """Envía a servicio de notificaciones"""
        response = requests.post(
            'http://notificaciones-api/eventos',
            json=datos,
            headers={'Content-Type': 'application/json'}
        )
        return response.status_code == 200

# Uso
conector = ConectorPagosLegacy()
datos_xml = "<pago><idPago>123</idPago>...</pago>"

# ETL Pipeline
datos_extraidos = conector.extraer_datos(datos_xml)
datos_transformados = conector.transformar_datos(datos_extraidos)
exito = conector.cargar_datos(datos_transformados)
```

**Menciona:**
- Patrón ETL (Extract, Transform, Load)
- Abstracción mediante interfaces
- Manejo de errores y reintentos
- Logging y monitoreo

---

### 5. Microservicios y Arquitectura Distribuida

#### Prepara esta explicación:

**Arquitectura en Phinx Lab:**

```
┌─────────────────┐
│  API Gateway    │  ← Nginx / Kong
└────────┬────────┘
         │
    ┌────┴─────────────────────┐
    │                          │
┌───▼────────┐        ┌───────▼────┐
│ Servicio   │        │ Servicio   │
│ Usuarios   │        │ Trámites   │
│ (FastAPI)  │        │ (FastAPI)  │
└────┬───────┘        └──────┬─────┘
     │                       │
     │    ┌──────────┐       │
     └────► Redis    ◄───────┘  ← Cache + Pub/Sub
          └────┬─────┘
               │
          ┌────▼─────┐
          │  Kafka   │  ← Event Bus
          └────┬─────┘
               │
     ┌─────────┴─────────┐
     │                   │
┌────▼──────┐    ┌───────▼────┐
│PostgreSQL │    │ Servicio   │
│ (Usuarios)│    │ Eventos    │
└───────────┘    └────────────┘
```

**Menciona:**
- Comunicación asíncrona con Kafka para eventos
- Redis para cache distribuido y pub/sub
- PostgreSQL con particionamiento por tenant
- Circuit breaker para tolerancia a fallos
- Health checks y observabilidad

---

## 🏭 Sistemas Industriales - Conceptos a Estudiar

### 1. ¿Qué es SCADA?

**Definición:**
> SCADA (Supervisory Control And Data Acquisition) es un sistema de control industrial que permite monitorear y controlar procesos industriales remotamente.

**Componentes:**
- **MTU** (Master Terminal Unit): Centro de control
- **RTU** (Remote Terminal Unit): Unidades remotas que recogen datos de sensores
- **HMI** (Human-Machine Interface): Interfaces gráficas para operadores
- **PLC** (Programmable Logic Controller): Controladores programables

**Tu conexión:**
> "Aunque no he trabajado con SCADA directamente, mi experiencia con sistemas distribuidos en tiempo real es muy aplicable. En mis proyectos con Kafka y Redis Pub/Sub, implementé arquitecturas similares donde múltiples nodos remotos envían datos a un sistema central que los procesa y reacciona en tiempo real."

---

### 2. Plataforma Ignition

**¿Qué es?**
Ignition es una plataforma SCADA moderna desarrollada por Inductive Automation. Es basada en web, usa Java, y tiene una arquitectura modular.

**Características clave:**
- **Unlimited licensing** (sin límite de tags)
- **Web-based** (HTML5)
- **SQL Bridge** (conexión directa con bases de datos)
- **Scripting** con Python (Jython)
- **Módulos** extensibles

**Tu punto de conexión:**
> "Me interesa especialmente que Ignition use Python para scripting. Mi experiencia con FastAPI y desarrollo de reglas de negocio en Python se traduciría naturalmente a escribir scripts en Ignition. Además, el concepto de SQL Bridge para extracción de datos es muy similar a los conectores SQL que he desarrollado."

**Preguntas inteligentes para hacer:**
- "¿Qué módulos de Ignition usan principalmente? ¿Perspective, Vision?"
- "¿Qué protocolos industriales manejan? ¿OPC-UA, Modbus?"
- "¿Cómo está estructurada la base de datos de tags? ¿Usan el historian de Ignition?"

---

### 3. Protocolos IoT / Industriales

#### **MQTT** (Message Queuing Telemetry Transport)
- Protocolo ligero para IoT
- Pub/Sub (similar a Redis Pub/Sub o Kafka)
- QoS (Quality of Service) en 3 niveles

**Tu conexión:**
> "Aunque no he usado MQTT directamente, he trabajado extensivamente con arquitecturas pub/sub usando Kafka y Redis. El concepto de topics, subscribers y QoS es muy similar."

#### **OPC-UA** (Open Platform Communications Unified Architecture)
- Estándar industrial para comunicación máquina-a-máquina
- Usado extensivamente en SCADA

#### **Modbus**
- Protocolo serial/TCP para comunicación con PLCs
- Maestro-esclavo

**Tu enfoque:**
> "Entiendo que estos protocolos son el lenguaje de los sistemas industriales. Mi experiencia integrando sistemas heterogéneos y desarrollando conectores personalizados me ha enseñado a aprender nuevos protocolos rápidamente. Cuando tuve que integrar el sistema legacy XML del GCBA, estudié la especificación, implementé el parser, y lo tuve funcionando en pocos días."

---

### 4. Oil & Gas - Conceptos Básicos

**Sectores:**
- **Upstream:** Exploración y producción (pozos)
- **Midstream:** Transporte (oleoductos, gasoductos)
- **Downstream:** Refinación y distribución

**Sistemas típicos:**
- SCADA para monitoreo de pozos, válvulas, presión
- Sistemas de telemetría en tiempo real
- Data historians (bases de datos de series temporales)
- Sistemas de seguridad (ESD - Emergency Shutdown)

**Tu enfoque:**
> "Entiendo que Oil & Gas tiene requisitos críticos de seguridad y alta disponibilidad. Mi experiencia con sistemas gubernamentales de miles de usuarios me ha enseñado la importancia de arquitecturas resilientes, tolerancia a fallos, y diseño pensando en edge cases. Estoy muy interesado en aprender las particularidades del sector."

---

## 🎤 Preguntas Frecuentes de Entrevista - Respuestas Preparadas

### 1. "Cuéntanos sobre un problema técnico complejo que hayas resuelto"

**Respuesta estructurada (método STAR):**

**Situación:**
> "En Aprende BA, el sistema estaba experimentando timeouts en la consulta de listados de alumnos durante horarios pico. Afectaba a miles de docentes."

**Tarea:**
> "Necesitaba identificar el cuello de botella y optimizar el sistema sin tiempo de inactividad."

**Acción:**
> "1. Usé EXPLAIN ANALYZE para identificar que había seq scans costosos
> 2. Descubrí que faltaban índices en columnas filtradas frecuentemente
> 3. Implementé índices compuestos considerando las queries más comunes
> 4. Reestructuré algunas queries complejas usando CTEs
> 5. Agregué caching con Redis para queries repetitivas
> 6. Implementé paginación en el backend para limitar resultados"

**Resultado:**
> "Reduje el tiempo de respuesta de 8s a 1.2s (85% mejora). Los timeouts desaparecieron y la experiencia de usuario mejoró drásticamente."

---

### 2. "¿Cómo manejas la integración entre sistemas legacy y modernos?"

**Respuesta:**

> "Mi enfoque es siempre crear una capa de abstracción mediante el patrón Adapter o Facade. 
>
> Por ejemplo, en el GCBA tenía que integrar un sistema legacy que usaba XML y SOAP con servicios modernos REST/JSON. Creé un servicio intermedio (conector) que:
>
> 1. **Extraía** datos del sistema legacy (parseaba XML)
> 2. **Transformaba** a un modelo de dominio interno normalizado
> 3. **Cargaba** en el formato que el sistema destino necesitaba
>
> Este patrón ETL me permitió:
> - Aislar la complejidad del sistema legacy
> - Testear cada parte independientemente
> - Agregar validaciones y manejo de errores
> - Evolucionar los sistemas de forma independiente
>
> Además, implementé reintentos exponenciales y circuit breakers para manejar fallos del sistema legacy sin afectar al resto."

---

### 3. "Explica cómo diseñarías un sistema para monitorear 1000 sensores en tiempo real"

**Respuesta arquitectónica:**

```
Sensores (1000) → Gateway Edge → Message Broker (Kafka) → Procesamiento → BD → Dashboard
```

**Diseño detallado:**

> "Para 1000 sensores enviando datos en tiempo real, diseñaría:
>
> **1. Capa de Ingesta:**
> - Sensores envían datos a un Gateway Edge (MQTT o HTTP)
> - El gateway valida, normaliza y publica a Kafka
> - Kafka como event bus para desacoplar ingesta de procesamiento
>
> **2. Capa de Procesamiento:**
> - Consumers de Kafka (FastAPI workers) procesan streams
> - Implementaría ventanas temporales para agregaciones
> - Detección de anomalías en tiempo real (valores fuera de rango)
> - FSM para cada sensor con estados: NORMAL, ALERTA, CRÍTICO, OFFLINE
>
> **3. Capa de Persistencia:**
> - TimescaleDB (extensión de PostgreSQL) para series temporales
> - Particionamiento por tiempo (diario)
> - Agregaciones pre-calculadas (avg por minuto, hora)
> - Redis para cache de último estado conocido
>
> **4. Capa de Presentación:**
> - API REST (FastAPI) para consultas
> - WebSockets para push de alertas en tiempo real
> - Dashboard React con actualización en vivo
>
> **Consideraciones:**
> - Escalabilidad horizontal (más workers si crece)
> - Tolerancia a fallos (si un worker cae, Kafka rebalancea)
> - Backpressure (si el procesamiento se atrasa)
> - Monitoring y alertas (Prometheus + Grafana)"

---

### 4. "¿Cómo aseguras la calidad del código?"

**Respuesta:**

> "Uso una combinación de herramientas y prácticas:
>
> **1. Antes de commitear:**
> - Linting (pylint, flake8 para Python)
> - Type checking (mypy)
> - Formateo automático (black)
> - Pre-commit hooks
>
> **2. Testing:**
> - Tests unitarios (pytest) con coverage >80%
> - Tests de integración para conectores
> - Tests de carga para endpoints críticos
>
> **3. Code Review:**
> - PRs revisados por al menos un compañero
> - Checklist: patrones, SOLID, performance, seguridad
>
> **4. Principios:**
> - SOLID (especialmente SRP y DIP)
> - DRY (abstraer lógica repetida)
> - KISS (soluciones simples primero)
>
> **5. Documentación:**
> - Docstrings en funciones públicas
> - README actualizado
> - Diagramas de arquitectura para sistemas complejos"

---

## 🚩 Preguntas para HACERLES a ellos

### Sobre el rol:
1. "¿Cuál es el stack del 'Core' del framework que mencionan? ¿En qué tecnologías está construido?"
2. "¿Qué tipos de bots desarrollaré? ¿Son bots de automatización, decisión, monitoreo?"
3. "¿Cómo es el proceso actual de deployment? ¿CI/CD, ambientes?"
4. "¿Qué sistemas industriales específicos estaré integrando? ¿Ignition, otros SCADA?"

### Sobre el equipo:
5. "¿Cómo está compuesto el equipo? ¿Con quién trabajaré directamente?"
6. "¿Cuál es la metodología de trabajo? ¿Scrum, Kanban?"
7. "¿Hay procesos de code review establecidos?"

### Sobre el proyecto:
8. "¿Cuál sería mi primer proyecto o desafío al incorporarme?"
9. "¿Qué volumen de datos maneja el sistema actualmente?"
10. "¿Hay plan de capacitación en Ignition/SCADA o esperan aprendizaje autónomo?"

### Sobre crecimiento:
11. "¿Hay oportunidades de trabajar en diferentes áreas del sistema con el tiempo?"
12. "¿Cómo es el proceso de feedback y evaluación de desempeño?"

---

## ✅ Checklist Pre-Entrevista

### 24 horas antes:
- [ ] Leer la documentación básica de Ignition (https://docs.inductiveautomation.com/)
- [ ] Ver un video de introducción a SCADA (YouTube)
- [ ] Repasar conceptos de FSM y patrones de diseño
- [ ] Preparar ejemplos concretos de tus proyectos

### 1 hora antes:
- [ ] Repasar esta guía
- [ ] Tener tu CV optimizado a mano
- [ ] Preparar ambiente (si es remoto): conexión, cámara, micrófono
- [ ] Tener abierto GitHub con tus proyectos principales

### Durante:
- [ ] Tomar notas de lo que te pregunten
- [ ] Hacer al menos 2-3 preguntas al final
- [ ] Mencionar tu interés genuino en aprender SCADA/Ignition
- [ ] Pedir timeline del proceso y próximos pasos

### Después:
- [ ] Enviar email de agradecimiento (dentro de 24hs)
- [ ] Hacer follow-up si no recibes respuesta en 1 semana

---

## 💡 Frases Clave para Usar

### Sobre aprendizaje:
> "Una de mis fortalezas es la velocidad de aprendizaje. Cuando tuve que incorporar IA/LLMs a mis proyectos, estudié la documentación, hice POCs, y lo tuve en producción en semanas."

### Sobre sistemas industriales:
> "Aunque no tengo experiencia directa con SCADA, los conceptos fundamentales de sistemas distribuidos en tiempo real, tolerancia a fallos, y procesamiento de eventos son muy transferibles. Estoy genuinamente entusiasmado por aprender las particularidades del dominio industrial."

### Sobre el rol:
> "La descripción del rol resuena mucho conmigo: construir interfaces, conectar sistemas, escribir reglas de negocio, trabajar con FSM. Son exactamente las cosas que he estado haciendo en mis últimos proyectos, y me encanta ese tipo de desafíos."

### Sobre tu approach:
> "Mi filosofía es escribir código pensando en el próximo desarrollador que lo va a leer, que probablemente sea yo en 6 meses. Por eso priorizo claridad, patrones de diseño establecidos, y documentación adecuada."

---

## 🎯 Actitud y Mindset

### ✅ Muestra:
- Humildad intelectual (reconoce lo que no sabes)
- Curiosidad genuina (haz preguntas)
- Proactividad (habla de cómo te preparaste para la entrevista)
- Ownership (usa 'implementé', 'diseñé', no 'participé')
- Pasión por resolver problemas técnicos

### ❌ Evita:
- Mentir o exagerar sobre lo que sabes
- Criticar tecnologías o enfoques
- Interrumpir al entrevistador
- Hablar mal de empleadores anteriores
- Ser vago ("hicimos cosas con Python")

---

## 📊 Sistema de Puntuación Mental

Durante la entrevista, evalúa mentalmente:

**Señales positivas (+):**
- Te hacen preguntas técnicas profundas (están interesados)
- Te preguntan sobre disponibilidad/salario (están considerándote)
- Te hablan en presente "cuando trabajes con nosotros" (buena señal)
- La entrevista dura más de lo planeado (están enganchados)

**Señales neutras (=):**
- Preguntas estándar de HR
- Te explican mucho sobre la empresa (podría ser protocolo)

**Señales negativas (-):**
- Entrevista muy corta (<20 min)
- No te hacen preguntas técnicas
- No te dejan hacer preguntas
- Respuestas vagas sobre el rol

---

## 🚀 Último Consejo

**Recuerda:** Eres un candidato MUY fuerte para esta posición.

- Tienes el seniority requerido ✅
- Tienes el stack técnico exacto ✅
- Tienes experiencia con sistemas de alto tráfico ✅
- Tienes FastAPI (deseable) ✅
- Tienes experiencia con FSM y reglas de negocio ✅

La única "debilidad" es la falta de experiencia directa con SCADA/Ignition, pero:
1. Es "experiencia o conocimiento" (no mandatorio)
2. Tienes conocimientos transferibles
3. Demuestras capacidad de aprender rápido

**Entra confiado, pero humilde. Muestra tu expertise, pero también tu disposición a aprender.**

¡Mucha suerte! 🍀

---

**Última revisión:** Agosto 2026
