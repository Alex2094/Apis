import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.utils.config import Config
from src.utils.logger import setup_logging
from src.dashboard.cli_dashboard import CLIDashboard

async def main():
    print("=== INICIANDO MAIN ===")
    setup_logging()
    config = Config.load()
    
    print("\n" + "="*70)
    print("PROYECTO INTEGRADOR DE APIS")
    print("="*70)
    print(f"\nUbicacion del proyecto: {Path(__file__).parent}")
    print("\nAPIs configuradas:")
    print(f"  - YouTube: {'Configurada' if config.get('YOUTUBE_API_KEY') else 'Falta configurar'}")
    print(f"  - Reddit: SIN AUTENTICACION (funciona sin credenciales)")
    print(f"  - NASA: {'Configurada' if config.get('NASA_API_KEY') else 'Falta configurar'}")
    print(f"  - OpenWeatherMap: {'Configurada' if config.get('OPENWEATHER_API_KEY') else 'Falta configurar'}")
    print("\n" + "="*70)
    print("Cargando dashboard...")
    
    dashboard = CLIDashboard(config)
    await dashboard.run()

if __name__ == "__main__":
    print("=== PUNTO DE ENTRADA ===")
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nPrograma terminado por el usuario")
        sys.exit(0)