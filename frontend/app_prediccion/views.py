import requests
from django.conf import settings
from django.shortcuts import render


def index(request):
    contexto = {
        "metros_cuadrados": "",
        "precio_estimado": None,
        "error": None,
    }

    if request.method == "POST":
        metros_raw = request.POST.get("metros_cuadrados", "").strip()
        contexto["metros_cuadrados"] = metros_raw

        try:
            metros = float(metros_raw)
            if metros <= 0:
                contexto["error"] = "Ingresa una superficie mayor a 0 m²."
                return render(request, "app_prediccion/index.html", contexto)

            response = requests.post(
                f"{settings.BACKEND_URL}/predict",
                json={"metros_cuadrados": metros},
                timeout=60,
            )

            if response.status_code == 200:
                data = response.json()
                precio = data["precio_estimado"]
                contexto["precio_estimado"] = f"{precio:,.0f}".replace(",", ".")
            else:
                detalle = response.json().get("detail", "Error en el servidor de predicción.")
                contexto["error"] = f"Error de la API: {detalle}"

        except ValueError:
            contexto["error"] = "Por favor ingresa un número válido."
        except requests.exceptions.ConnectionError:
            contexto["error"] = (
                "No se pudo conectar con el backend. Verifica que FastAPI esté encendido en el puerto 8000."
            )
        except Exception as e:
            contexto["error"] = f"Ocurrió un error inesperado: {e}"

    return render(request, "app_prediccion/index.html", contexto)