# ¿A quién priorizar en servicio al cliente?

Ejercicio de portafolio con [datos sintéticos de Keimi](https://github.com/tatiana441/customer-satisfaction-analysis). Desde model, ejecutar con Python 3.12.

    python -m pip install -r requirements.txt
    python csat.py

También admite una ruta local al CSV como argumento. La fuente remota puede cambiar. El corte analizado incluye julio a septiembre de 2024. Se consideran negativas Dissatisfied y Very dissatisfied. Las respuestas neutrales cuentan como no negativas. Hay 40 negativas en 244 respuestas de 5.000 casos únicos. Se desconoce el resultado del 95,12 % restante.

Entrenamiento con 161 respuestas de julio y agosto por fecha de cierre. Prueba en septiembre con 83 respuestas, 12 negativas. Variables categóricas de canal, solicitud y tipología, asumiendo que se conocen al inicio. Confirmar ese supuesto antes de cualquier uso. Se excluyen comentarios y motivos posteriores a la encuesta para evitar fuga de información.

La precisión promedio (AP) pasa de 0,1446 con puntuación constante a 0,1647. ROC AUC de 0,5117. Con solo 12 positivos en prueba, no hay base suficiente para desplegar. No se ha demostrado mejora estadística ni generalización a casos sin respuesta. Próxima prueba propuesta con más meses, auditoría de cobertura por canal y precisión entre los primeros casos según capacidad del equipo.
