var CryptoJS = require("crypto-js");

function MD5(e) {
    return CryptoJS.MD5(e).toString();
}

console.log(MD5('123456')); // 输出: e10adc3949ba59abbe56e057f20f883e

//e10adc3949ba59abbe56e057f20f883e
//e10adc3949ba59abbe56e057f20f883e