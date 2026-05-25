# Python 3.14.4
# utf-8
 
import os
import subprocess
 
 
# Tarea 1
 
archivos = os.listdir()
for archivo in archivos:
    print(archivo)
 
 
# Tarea 2
 
resultado = subprocess.run(["dir", "/B"], shell=True, capture_output=True, text=True)
print(resultado.stdout)
 
 
# Tarea 3
 
resultado = subprocess.run(["powershell", "-Command", "ls"], capture_output=True, text=True)
print(resultado.stdout)
 
 
# Tarea 4
 
resultado = subprocess.run(
    ["powershell", "-Command", "ls ChoripanMalware.py"], 
    capture_output=True, 
    text=True)
print(resultado.stdout)
 
 
#Tarea 5
 
print(f'Gathering system information with command: {"cmd"} {"/c systeminfo"}')
resultado = subprocess.run(["cmd", "/c systeminfo"], capture_output=True, text=True)
print(resultado.stdout)
 
 
# Tarea 6
 
commandArgument = "-Command \"Get-Volume | Select-Object @{Name='Unidad'; Expression={$_.DriveLetter}}, @{Name='Formato'; Expression={$_.FileSystem}}, @{Name='GB Total'; Expression={[math]::round($_.Size/1GB, 2)}}, @{Name='GB Libres'; Expression={[math]::round($_.SizeRemaining/1GB, 2)}}\""
 
print(f'Gathering disk space information with command: {"powershell"}')
resultado = subprocess.run(f"{"powershell"} {commandArgument}", shell=True, capture_output=True, text=True)
print(resultado.stdout)