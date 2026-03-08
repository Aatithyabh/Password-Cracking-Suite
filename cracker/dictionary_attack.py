from cracker.hash_utils import generate_hash
import bcrypt
import concurrent.futures
import os


BATCH_SIZE = 10000  # Adjustable batch size


def process_batch(batch, target_hash, algorithm):
    local_attempts = 0

    for guess in batch:
        local_attempts += 1
        guess = guess.strip()

        if algorithm == "bcrypt":
            if bcrypt.checkpw(guess.encode(), target_hash.encode()):
                return guess, local_attempts
        else:
            guess_hash = generate_hash(guess, algorithm)
            if guess_hash == target_hash:
                return guess, local_attempts

    return None, local_attempts


def dictionary_attack(target_hash: str, wordlist_path: str, algorithm: str):
    cpu_count = os.cpu_count()
    print(f"[*] Using {cpu_count} CPU cores")
    print(f"[*] Streaming wordlist in batches of {BATCH_SIZE}")

    total_attempts = 0

    try:
        with concurrent.futures.ProcessPoolExecutor(max_workers=cpu_count) as executor:
            futures = []

            with open(wordlist_path, "r", encoding="latin-1") as file:
                batch = []

                for line in file:
                    batch.append(line)

                    if len(batch) >= BATCH_SIZE:
                        futures.append(
                            executor.submit(process_batch, batch, target_hash, algorithm)
                        )
                        batch = []

                if batch:
                    futures.append(
                        executor.submit(process_batch, batch, target_hash, algorithm)
                    )

            for future in concurrent.futures.as_completed(futures):
                result, attempts = future.result()
                total_attempts += attempts

                if result:
                    executor.shutdown(wait=False, cancel_futures=True)
                    return result, total_attempts

    except FileNotFoundError:
        print("[!] Wordlist file not found.")
        return None, 0

    return None, total_attempts