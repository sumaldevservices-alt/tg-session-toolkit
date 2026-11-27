import argparse
import sys
import json
from tg_session_toolkit.decoder import identify_and_decode
from tg_session_toolkit.models import DC_LOCATIONS


def main():
    parser = argparse.ArgumentParser(
        description="Telegram Session Toolkit CLI - Decode, validate & inspect MTProto session strings safely."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # inspect
    inspect_parser = subparsers.add_parser("inspect", help="Inspect a session string (Telethon or Pyrogram)")
    inspect_parser.add_argument("session", help="Session string to inspect")
    inspect_parser.add_argument("--json", action="store_true", help="Output raw JSON")

    # dc-list
    subparsers.add_parser("dc-list", help="List Telegram Datacenters and locations")

    args = parser.parse_args()

    if args.command == "inspect":
        try:
            info = identify_and_decode(args.session)
            if args.json:
                print(json.dumps(info.to_dict(), indent=2))
            else:
                print("========================================")
                print(f" Framework:       {info.framework.upper()}")
                print(f" Datacenter:      {info.dc_location}")
                print(f" IP Address:      {info.ip or 'Auto'}")
                print(f" Port:            {info.port or 443}")
                print(f" Auth Key Valid:  {'YES (256-bit AES/RSA)' if info.auth_key_valid else 'NO'}")
                if info.user_id:
                    print(f" Telegram User:   {info.user_id}")
                if info.is_bot is not None:
                    print(f" Account Type:    {'Bot Account' if info.is_bot else 'User Account'}")
                if info.test_mode:
                    print(f" Test Server:     YES")
                print("========================================")
        except Exception as e:
            print(f"[ERROR] Failed to decode session: {e}", file=sys.stderr)
            sys.exit(1)

    elif args.command == "dc-list":
        print("Telegram Datacenter Network:")
        for dc_id, data in DC_LOCATIONS.items():
            print(f"  [DC{dc_id}] {data['name']} - Default IP: {data['ip']} ({data['region']})")


if __name__ == "__main__":
    main()
