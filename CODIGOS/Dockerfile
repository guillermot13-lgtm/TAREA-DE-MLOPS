# Usa una imagen base de Python
FROM python:3.10.11-buster

# Crea y establece el directorio de trabajo
WORKDIR /build

# Copia primero el archivo de requerimientos
COPY requirements.txt .

# --- PASO CLAVE ---
# Actualiza pip a la última versión
RUN python -m pip install --upgrade pip

# Ahora sí, instala las dependencias de Python con el pip actualizado
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del código de la aplicación
COPY . .

# Comando para ejecutar la aplicación (ajústalo a tu necesidad)
# CMD ["python", "tu_script_principal.py"]