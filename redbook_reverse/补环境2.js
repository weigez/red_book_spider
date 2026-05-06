// ========== 1. 模拟浏览器全局对象 ==========
global.window = global;
global.globalThis = global;
global.self = global;
global.top = global;

// 补充缺失的全局变量（避免 undefined）
global.screen = {};
global.history = {};

// window 方法
window.addEventListener = function () {};
window.Screen = function () {};
window.MouseEvent = function () {};
window.mnsv2 = function (){};

// XMLHttpRequest
function XMLHttpRequest() {}
XMLHttpRequest.prototype.open = function () {};
XMLHttpRequest.prototype.send = function () {};
XMLHttpRequest.prototype.addEventListener = function () {};
XMLHttpRequest.prototype.setRequestHeader = function () {};
window.XMLHttpRequest = XMLHttpRequest;

// Navigator
function Navigator() {}
Navigator.prototype.webdriver = false;
Navigator.prototype.userAgent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36';
global.navigator = new Navigator();
window.Navigator = Navigator;

// Element
function Element() {}
Element.prototype.getAttribute = function () {};
Element.prototype.removeChild = function () {};

// Document
function Document() {}
Document.prototype.all = new Element();
Document.prototype.body = new Element();
Document.prototype.cookie = '';
Document.prototype.addEventListener = function () {};
Document.prototype.documentElement = new Element();
Document.prototype.getElementsByTagName = function (tag_name) {
    if (tag_name === '*') return [];
    return [];
};
global.document = new Document();

// location
global.location = {
    "ancestorOrigins": {},
    "href": "https://www.xiaohongshu.com/explore?channel_id=homefeed.fashion_v3",
    "origin": "https://www.xiaohongshu.com",
    "protocol": "https:",
    "host": "www.xiaohongshu.com",
    "hostname": "www.xiaohongshu.com",
    "port": "",
    "pathname": "/explore",
    "search": "?channel_id=homefeed.fashion_v3",
    "hash": ""
};

// ========== 2. 安全的代理函数（无 eval！）==========
function get_environmet(proxy_array) {
    for (let i = 0; i < proxy_array.length; i++) {
        const name = proxy_array[i];

        // 特殊处理带点的路径，如 'document.addEventListener'
        let target, parent, prop;
        if (name.includes('.')) {
            const parts = name.split('.');
            prop = parts.pop();
            parent = global;
            for (const part of parts) {
                if (parent[part] === undefined) parent[part] = {};
                parent = parent[part];
            }
            target = parent[prop];
            if (target === undefined) {
                target = function () {}; // 默认为空函数
            }
        } else {
            target = global[name];
            if (target === undefined) {
                target = {}; // 未定义则初始化为空对象
            }
        }

        // 构造 handler（真实对象，不是字符串！）
        const handler = {
            get(target, property, receiver) {
                console.log('方法: get', '对象:', name, '属性:', String(property), '属性类型:', typeof property, '属性值类型:', typeof target[property]);
                return target[property];
            },
            set(target, property, value, receiver) {
                console.log('方法: set', '对象:', name, '属性:', String(property), '属性类型:', typeof property, '新值类型:', typeof value);
                return Reflect.set(target, property, value, receiver);
            }
        };

        const proxy = new Proxy(target, handler);

        // 重新赋值回原位置
        if (name.includes('.')) {
            parent[prop] = proxy;
        } else {
            global[name] = proxy;
        }
    }
}

// ========== 3. 执行代理 ==========
let proxy_array = [
    'window',
    'document',
    'navigator',
    'globalThis',
    'screen',
    'history',
    'location',
    'document.addEventListener',
    'document.documentElement'
];

get_environmet(proxy_array);

// ========== 4. 测试（可选）==========
// console.log("✅ 环境补全完成");
// console.log("navigator.webdriver:", navigator.webdriver);
// console.log("location.href:", location.href);