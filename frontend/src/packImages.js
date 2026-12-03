// Zdjęcia paczek: kod wydania -> plik z assets/boosters/. Wydanie bez wpisu pokazuje mockup paczki.
// Vite podmienia import obrazu na adres pliku w gotowej aplikacji.
//
// Uwaga: plik ma w nazwie "2ED", ale przedstawia paczkę Arabian Nights, dlatego jest przypisany do ARN.
// "-800" to zmniejszona kopia pliku 1993-2ED-booster-upscaled.webp (800 px wysokości, ok. 80 KB zamiast 2,3 MB);
// scena pokazuje paczkę w wysokości 400 px, więc 800 px wystarcza też na ekranach o podwójnej gęstości.
import arabianNightsPack from './assets/boosters/1993-2ED-booster-upscaled-800.webp'

const PACK_IMAGES = {
  ARN: arabianNightsPack,
}

/**
 * Adres zdjęcia paczki wydania albo pusty tekst, gdy wydanie nie ma zdjęcia.
 * @param {string} setCode
 * @returns {string}
 */
export function getPackImage(setCode) {
  return PACK_IMAGES[setCode] ?? ''
}
