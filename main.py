import argparse
import getpass

from password_tools import check_strength, generate_password


def main():
    parser = argparse.ArgumentParser(
        description="Check password strength or generate a new password."
    )
    parser.add_argument(
        "--check",
        nargs="?",
        const="",
        help="Check the strength of a password. Leave the value empty to type it in securely.",
    )
    parser.add_argument(
        "--generate",
        type=int,
        help="Generate a new password with the specified length.",
    )

    args = parser.parse_args()

    if args.check is not None:
        password = args.check or getpass.getpass("Enter password: ")
        report = check_strength(password)
        print(f"Strength: {report.label} (Score: {report.score}/4)")
        print(f"Estimated entropy: {report.entropy_bits} bits")
        if report.suggestions:
            print("Suggestions:")
            for suggestion in report.suggestions:
                print(f"  - {suggestion}")

    elif args.generate:
        password = generate_password(args.generate)
        print(f"Generated password: {password}")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()