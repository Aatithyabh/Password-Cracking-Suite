import time
import argparse

from cracker.dictionary_attack import dictionary_attack
from cracker.hash_utils import generate_hash, detect_hash_type


def main():
    parser = argparse.ArgumentParser(
        description="Offline Password Cracking Tool (Educational & Authorized Use Only)"
    )

    # ---------------- HASH MODE ----------------
    parser.add_argument(
        "--make-hash",
        action="store_true",
        help="Generate hash from password"
    )

    parser.add_argument(
        "--password",
        help="Plaintext password (used with --make-hash)"
    )

    # ---------------- CRACK MODE ----------------
    parser.add_argument(
        "--hash",
        help="Target hash to crack"
    )

    parser.add_argument(
        "--algo",
        choices=["md5", "sha1", "sha256", "bcrypt"],
        default=None,
        help="Hashing algorithm (optional: auto-detected if omitted)"
    )

    parser.add_argument(
        "--wordlist",
        help="Path to password wordlist"
    )

    args = parser.parse_args()

    # ---------- HASH GENERATION MODE ----------
    if args.make_hash:
        if not args.password:
            print("[!] Error: --password required with --make-hash")
            return

        algorithm = args.algo if args.algo else "sha256"

        hashed = generate_hash(args.password, algorithm)

        print("[*] Algorithm :", algorithm)
        print("[*] Password  :", args.password)
        print("[*] Hash      :", hashed)
        return

    # ---------- CRACKING MODE ----------
    if not args.hash or not args.wordlist:
        print("[!] Error: --hash and --wordlist required for cracking mode")
        return

    # Auto-detect algorithm if not provided
    if args.algo:
        algorithm = args.algo
    else:
        algorithm = detect_hash_type(args.hash)
        print(f"[*] Auto-detected hash type: {algorithm}")

    print("[*] Starting dictionary attack...")
    print(f"[*] Wordlist: {args.wordlist}")
    print(f"[*] Algorithm: {algorithm}")

    start_time = time.time()

    result, attempts = dictionary_attack(
        target_hash=args.hash,
        wordlist_path=args.wordlist,
        algorithm=algorithm
    )

    end_time = time.time()
    elapsed = end_time - start_time

    if result:
        print(f"\n[+] Password cracked: {result}")
    else:
        print("\n[-] Password not found")

    print(f"[*] Total attempts: {attempts}")
    print(f"[*] Time taken: {elapsed:.2f} seconds")

    if elapsed > 0:
        print(f"[*] Hashes per second: {attempts / elapsed:.2f}")


if __name__ == "__main__":
    main()