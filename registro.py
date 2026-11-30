from supabase import create_client, Client

# 1. Credenciales de conexión (sustituir con las de tu proyecto)
URL = "https://jlvwpichejpxdsfhdbhk.supabase.co"
KEY = "sb_publishable_Fya_hsxEDjzc1_QPpqiXrQ_BI08AHuq"

supabase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE USUARIOS ===")
correo = input("Ingresa tu correo electrónico: ")
contrasena = input("Crea una contraseña (mínimo 6 caracteres): ")

# 2. Registro y envío automático de correo de verificación
try:
  respuesta = supabase.auth.sign_up({
    "email": correo,
    "password": contrasena
  })
  print("\n¡Registro exitoso!")
  print("Se ha enviado un correo de verificación a :", correo)
  print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
  print("\nOcurrió un error al registrar:", error)
