/** Verified existing-source variants; unverified images keep their original URL. */
const variants:Record<string,string>={
  "https://images-na.ssl-images-amazon.com/images/I/413UbvFqxSL._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/413UbvFqxSL._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/413UbvFqxSL._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/51LP6S9RJ9L._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/51LP6S9RJ9L._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/51LP6S9RJ9L._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/51c-rKLj81L._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/51c-rKLj81L._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/51c-rKLj81L._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/51k2g057h5L._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/51k2g057h5L._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/51k2g057h5L._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/61K2CN-F2iL._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/61K2CN-F2iL._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/61K2CN-F2iL._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/61prMMOC-QL._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/61prMMOC-QL._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/61prMMOC-QL._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/61sVMjRFaUL._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/61sVMjRFaUL._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/61sVMjRFaUL._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/711ugJ+ad4L._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/711ugJ+ad4L._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/711ugJ+ad4L._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/71RRkmjGoEL._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/71RRkmjGoEL._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/71RRkmjGoEL._AC_US600_.jpg 600w",
  "https://images-na.ssl-images-amazon.com/images/I/81nzbBp2pkL._AC_US600_.jpg": "https://images-na.ssl-images-amazon.com/images/I/81nzbBp2pkL._AC_US360_.jpg 360w, https://images-na.ssl-images-amazon.com/images/I/81nzbBp2pkL._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/21hmTJO91UL._AC_US600_.jpg": "https://m.media-amazon.com/images/I/21hmTJO91UL._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/21hmTJO91UL._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/318faSLIFeL._AC_US600_.jpg": "https://m.media-amazon.com/images/I/318faSLIFeL._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/318faSLIFeL._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/31Nr35JXX7L._AC_US600_.jpg": "https://m.media-amazon.com/images/I/31Nr35JXX7L._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/31Nr35JXX7L._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/31VRnkeS1ML._AC_US600_.jpg": "https://m.media-amazon.com/images/I/31VRnkeS1ML._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/31VRnkeS1ML._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/31XSIqtJQ+L._AC_US600_.jpg": "https://m.media-amazon.com/images/I/31XSIqtJQ+L._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/31XSIqtJQ+L._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/31h2pGOqiAL._AC_US600_.jpg": "https://m.media-amazon.com/images/I/31h2pGOqiAL._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/31h2pGOqiAL._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/41TFuIwjFiL._AC_US600_.jpg": "https://m.media-amazon.com/images/I/41TFuIwjFiL._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/41TFuIwjFiL._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/41ZVjpENpKL._AC_US600_.jpg": "https://m.media-amazon.com/images/I/41ZVjpENpKL._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/41ZVjpENpKL._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/41bFvHSw1cL._AC_US600_.jpg": "https://m.media-amazon.com/images/I/41bFvHSw1cL._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/41bFvHSw1cL._AC_US600_.jpg 600w",
  "https://m.media-amazon.com/images/I/41v5yqhOsNL._AC_US600_.jpg": "https://m.media-amazon.com/images/I/41v5yqhOsNL._AC_US360_.jpg 360w, https://m.media-amazon.com/images/I/41v5yqhOsNL._AC_US600_.jpg 600w"
};
export const productImageSrcset=(src:string)=>variants[src];
