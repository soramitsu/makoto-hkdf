//! Independent public inputs for the Makoto HMAC-SHA-256 and HKDF-SHA-256 consumers.
use hkdf::Hkdf;
use hmac::{Hmac, KeyInit, Mac};
use sha2::Sha256;

fn emit(data: &[u8]) {
    for byte in data {
        print!("{byte} ");
    }
    println!();
}

fn tag(key: &[u8], message: &[u8]) {
    let mut mac = Hmac::<Sha256>::new_from_slice(key).unwrap();
    mac.update(message);
    emit(&mac.finalize().into_bytes());
}

fn main() {
    let sequence: Vec<_> = (0..=255u8).collect();
    tag(&[0xab; 64], &sequence);
    tag(&[], &[]);
    let salt = [0xbc; 65];
    let (prk, hkdf) = Hkdf::<Sha256>::extract(Some(&salt), &sequence);
    emit(&prk);
    let mut output = [0; 65];
    hkdf.expand(&sequence, &mut output).unwrap();
    emit(&output);
    let mut external = [0; 32];
    Hkdf::<Sha256>::from_prk(&salt)
        .unwrap()
        .expand(&[], &mut external)
        .unwrap();
    emit(&external);
    let mut maximum = [0; 8160];
    Hkdf::<Sha256>::from_prk(&[0x11; 32])
        .unwrap()
        .expand(b"maximum", &mut maximum)
        .unwrap();
    emit(&maximum);
}
