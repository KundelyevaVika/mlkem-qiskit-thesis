import time
# to work with ML-KEM
import oqs

# kem_name - name of model ("ML-KEM-512, ...")
# n_iter - how many times run func. One cycle executes tens of milliseconds, but this result is unreliable
# due to CPU cache, timer etc., so it's better to measure several times and take mean (less noise)
def run(kem_name, n_iter = 1000):
    # with - memory of C library will be freed up after execution
    # create KEM object for Alice
    with oqs.KeyEncapsulation(kem_name) as alice:
        # KeyGen, returns public key
        pk = alice.generate_keypair()
        # take out secret key from Alice
        sk = alice.export_secret_key()

        # create KEM object for Bob
        # Alice stays opened
        with oqs.KeyEncapsulation(kem_name) as bob:
            # Encaps
            # Bob knows only pk
            # by encapsulation Bob gets ct - cipher text, ss_bob - shared secret K (Bob created)
            ct, ss_bob = bob.encap_secret(pk)
            # Decaps
            # returns shared key K
            ss_alice = alice.decap_secret(ct)
            # check if Bob's shared key and Alice's shared key are the same
            assert ss_alice == ss_bob

            # dictionary with sizes of fields
            sizes = {"pk":len(pk), "sk":len(sk), "ct":len(ct), "ss":len(ss_bob)}

            # calculate mean time of encapsulation
            # perf_counter() - the most precise timer for tiny intervals
            t0 = time.perf_counter()
            for _ in range(n_iter):
                bob.encap_secret(pk)
            t_enc = (time.perf_counter() - t0) / n_iter
            
            t0 = time.perf_counter()
            for _ in range(n_iter):
                alice.decap_secret(ct)
            t_dec = (time.perf_counter() - t0) / n_iter
    return sizes, t_enc, t_dec

print(run("ML-KEM-512"))
for name in ["ML-KEM-512", "ML-KEM-768", "ML-KEM-1024"]:
    sizes, t_enc, t_dec = run(name)
    # * 1e6 - transform seconds into microseconds
    print(name, sizes, f"t_enc: {t_enc * 1e6:.1f} t_dec: {t_dec * 1e6:.1f}")

# program runs a bit slower on Python than on C becuase of the Python wrapper