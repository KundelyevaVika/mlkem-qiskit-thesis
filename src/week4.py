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

            sizes = {"pk":len(pk), }
