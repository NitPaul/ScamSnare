#!/usr/bin/env python3
"""
ScamSnare — CLI Entry Point

Starts the ScamSnare server with optional ngrok tunnel
for remote access. Run with --help for all options.
"""

import argparse
import sys

from app import create_app
from app.config import Config


BANNER = r"""
    ╔══════════════════════════════════════════════════════╗
    ║                                                      ║
    ║   ███████╗ ██████╗ █████╗ ███╗   ███╗                ║
    ║   ██╔════╝██╔════╝██╔══██╗████╗ ████║                ║
    ║   ███████╗██║     ███████║██╔████╔██║                ║
    ║   ╚════██║██║     ██╔══██║██║╚██╔╝██║                ║
    ║   ███████║╚██████╗██║  ██║██║ ╚═╝ ██║                ║
    ║   ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝     ╚═╝                ║
    ║                                                      ║
    ║      ███████╗███╗   ██╗ █████╗ ██████╗ ███████╗      ║
    ║      ██╔════╝████╗  ██║██╔══██╗██╔══██╗██╔════╝      ║
    ║      ███████╗██╔██╗ ██║███████║██████╔╝█████╗        ║
    ║      ╚════██║██║╚██╗██║██╔══██║██╔══██╗██╔══╝        ║
    ║      ███████║██║ ╚████║██║  ██║██║  ██║███████╗      ║
    ║      ╚══════╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝      ║
    ║                                                      ║
    ║   Cybersecurity Awareness & Scammer Identification   ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
"""


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="ScamSnare — Scammer Identification Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Example: python run.py --port 5000 --no-tunnel"
    )
    parser.add_argument(
        "--port", "-p",
        type=int,
        default=Config.PORT,
        help=f"Port to run the server on (default: {Config.PORT})"
    )
    parser.add_argument(
        "--no-tunnel",
        action="store_true",
        help="Run locally without ngrok tunnel"
    )
    parser.add_argument(
        "--debug", "-d",
        action="store_true",
        help="Enable debug mode"
    )
    return parser.parse_args()


def main():
    """Main entry point for ScamSnare."""
    args = parse_args()

    print(BANNER)

    # Override config with CLI args
    if args.debug:
        Config.DEBUG = True

    app = create_app(Config)
    port = args.port

    if args.no_tunnel:
        # Local only
        print(f"\n  🌐 Local server: http://localhost:{port}")
        print(f"  📊 Dashboard:    http://localhost:{port}/dashboard")
        print(f"\n  {'─' * 50}\n")
    else:
        # Start ngrok tunnel
        try:
            from pyngrok import ngrok

            if Config.NGROK_AUTH_TOKEN:
                ngrok.set_auth_token(Config.NGROK_AUTH_TOKEN)

            public_url = ngrok.connect(port).public_url

            print(f"\n  🔗 SHARE THIS LINK (game):")
            print(f"  ╔══════════════════════════════════════════════╗")
            print(f"  ║  {public_url:<44}║")
            print(f"  ╚══════════════════════════════════════════════╝")
            print(f"\n  📊 Dashboard: http://localhost:{port}/dashboard")
            print(f"  🔑 Admin Token: {Config.ADMIN_TOKEN}")
            print(f"\n  {'─' * 50}\n")

        except ImportError:
            print("\n  ⚠️  pyngrok not installed. Running locally only.")
            print(f"  🌐 Local: http://localhost:{port}\n")
        except Exception as e:
            print(f"\n  ⚠️  Ngrok error: {e}")
            print(f"  🌐 Falling back to local: http://localhost:{port}\n")

    app.run(
        host="0.0.0.0",
        port=port,
        debug=args.debug
    )


if __name__ == "__main__":
    main()
