# -*- coding: utf-8 -*-
from rsagestion import RsaGestion
from hashgestion import HashGestion
from aesgestion import AesGestion

print("Test SHA256")

monSha = HashGestion()
hashStr = monSha.calculate_sha256("Test")
print(hashStr)

monFichier = monSha.calculate_file_sha256("act06-stackoverflow_E.pdf")
print("SHA-256 FICHIER")
print(f"Empreinte SHA-256 : {monFichier}\n")

print("\nTest AES")

MonAes = AesGestion()
MonAes.generate_aes_key()
MonAes.save_aes_key_to_file("cleAes.key")
MonAes.load_aes_key_from_file("cleAes.key")

plaintext = "Ceci est un message secret"
encrypted_b64 = MonAes.encrypt_string_to_base64(plaintext)
print("Chaine AES cryptee (base64)")
print(encrypted_b64)
decrypted_text = MonAes.decrypt_string_from_base64(encrypted_b64)
print("Chaine decryptee")
print(decrypted_text)

MonAes.encrypt_file("act06-stackoverflow_E.pdf", "act06-stackoverflow_E.pdf.aes")
print("Fichier chiffre : act06-stackoverflow_E.pdf.aes")
MonAes.decrypt_file("act06-stackoverflow_E.pdf.aes", "act06-stackoverflow_E_decrypted.pdf")
print("Fichier dechiffre : act06-stackoverflow_E_decrypted.pdf")


print("\nTest RSA")

monRsa = RsaGestion()
monRsa.generation_clef("rsa_public.pem", "rsa_private.pem", 2048)
monRsa.chargement_clefs("rsa_public.pem", "rsa_private.pem")

plaintext_rsa = "Message court RSA"
encrypted_rsa = monRsa.chiffrement_rsa(plaintext_rsa)
print("Message chiffre RSA (base64)")
print(encrypted_rsa)
decrypted_rsa = monRsa.dechiffrement_rsa(encrypted_rsa)
print("Message dechiffre RSA")
print(decrypted_rsa)

