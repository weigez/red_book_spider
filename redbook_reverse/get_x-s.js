require("./补环境脚本")
require("./03_source_code")

var CryptoJS = require("crypto-js");
var f = [
    "Z",
    "m",
    "s",
    "e",
    "r",
    "b",
    "B",
    "o",
    "H",
    "Q",
    "t",
    "N",
    "P",
    "+",
    "w",
    "O",
    "c",
    "z",
    "a",
    "/",
    "L",
    "p",
    "n",
    "g",
    "G",
    "8",
    "y",
    "J",
    "q",
    "4",
    "2",
    "K",
    "W",
    "Y",
    "j",
    "0",
    "D",
    "S",
    "f",
    "d",
    "i",
    "k",
    "x",
    "3",
    "V",
    "T",
    "1",
    "6",
    "I",
    "l",
    "U",
    "A",
    "F",
    "M",
    "9",
    "7",
    "h",
    "E",
    "C",
    "v",
    "u",
    "R",
    "X",
    "5"
]

function MD5(e){
    return CryptoJS.MD5(e).toString();
}
// console.log(MD5("123456"));
function encodeUtf8(e) {
    for (var r = encodeURIComponent(e), a = [], f = 0; f < r.length; f++) {
        var c = r.charAt(f);
        if ("%" === c) {
            var d = parseInt(r.charAt(f + 1) + r.charAt(f + 2), 16);
            a.push(d),
                f += 2
        } else
            a.push(c.charCodeAt(0))
    }
    return a
}

function tripletToBase64(e) {
    return f[e >> 18 & 63] + f[e >> 12 & 63] + f[e >> 6 & 63] + f[63 & e]
}

function encodeChunk(e, r, a) {
    for (var f, c = [], d = r; d < a; d += 3)
        f = (e[d] << 16 & 0xff0000) + (e[d + 1] << 8 & 65280) + (255 & e[d + 2]),
            c.push(tripletToBase64(f));
    return c.join("")
}

function b64Encode(e) {
    for (var r, a = e.length, c = a % 3, d = [], s = 16383, u = 0, l = a - c; u < l; u += s)
        d.push(encodeChunk(e, u, u + s > l ? l : u + s));
    return 1 === c ? (r = e[a - 1],
        d.push(f[r >> 2] + f[r << 4 & 63] + "==")) : 2 === c && (r = (e[a - 2] << 8) + e[a - 1],
        d.push(f[r >> 10] + f[r >> 4 & 63] + f[r << 2 & 63] + "=")),
        d.join("")
          }

function get_x_s(jsonStr){
    var f = "/api/sns/web/unread_count"
    var c = MD5([f].join(""))
    var d = MD5(f)
    var s = window.mnsv2(f, c, d)
    var  l = {
        x0: "4.3.5",
        x1: "xhs-pc-web",
        x2: 'Mac OS',
        x3: s,
        x4: ''
    };
    return "XYS_" + b64Encode(encodeUtf8(JSON.stringify(l)))
}

console.log(get_x_s());
console.log(get_x_s().length);
