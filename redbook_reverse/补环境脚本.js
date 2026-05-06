function get_enviroment(proxy_array) {
    for (let i = 0; i < proxy_array.length; i++) {
        handler = `{
            get: function(target, property, receiver) {
                console.log('方法: get', '对象: ${proxy_array[i]}', '属性: ', property, '属性类型: ', typeof property, '属性值类型: ', typeof target[property]);
                return target[property];
            },
            set: function(target, property, value, receiver) {
                console.log('方法: set', '对象: ${proxy_array[i]}', '属性: ', property, '属性类型: ', typeof property, '属性值类型: ', typeof target[property]);
                return Reflect.set(...arguments);
                }
            }`;
        eval(`
            try {
                ${proxy_array[i]};
                ${proxy_array[i]} = new Proxy(${proxy_array[i]}, ${handler});
            } catch (e) {
                ${proxy_array[i]} = {};
                ${proxy_array[i]} = new Proxy(${proxy_array[i]}, ${handler});
            }
        `);
    }
}

window = globalThis
window.window = window.top = window.self = window
window.addEventListener = function() {}
window.Screen = function() {}
window.MouseEvent = function() {}

// XMLHttpRequest
function XMLHttpRequest(){}
XMLHttpRequest.prototype.open = function() {};
XMLHttpRequest.prototype.send = function() {};
XMLHttpRequest.prototype.addEventListener = function() {};
XMLHttpRequest.prototype.setRequestHeader = function() {};
window.XMLHttpRequest = XMLHttpRequest;

// navigator
function Navigator() {} // 定义一个Navigator类
Navigator.prototype.webdriver = false
Navigator.prototype.userAgent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36'
navigator = new Navigator() // 实例化对象
window.Navigator = Navigator // 赋给全局变量Navigator

// document
// 创建一个Element类
function Element() {}
Element.prototype.getAttribute = function() {}
Element.prototype.removeChild = function() {}

function Document() {} // 创建一个Document类
Document.prototype.all = new Element()
Document.prototype.body = new Element()
Document.prototype.cookie = 'abRequestId=9d4c2a8a-66c7-5b56-8d12-84ccb5bcde6e; xsecappid=xhs-pc-web; a1=197daf8b936f2p7trdrylbhh1ur5unfj9kf8t4gim50000396925; webId=14d90abfe0822222c29a897ed0d261f9; gid=yjWf0iYfyYjiyjWf0iYDjT4kqKiJUW9FfFv1i36Dxxy7FY2827IiV9888qjKjJ2820YiSd08; webBuild=5.8.0; loadts=1769919554927; websectiga=7750c37de43b7be9de8ed9ff8ea0e576519e8cd2157322eb972ecb429a7735d4'
Document.prototype.addEventListener = function() {}
Document.prototype.documentElement = new Element()
Document.prototype.getElementsByTagName = function(tag_name){
    // console.log('方法: getElementsByTagName', '参数:', tag_name)
    if (tag_name === '*') {
        return []
    }
}

document = new Document() // 实例化对象
location = {
    "ancestorOrigins": {},
    "href": "https://www.xiaohongshu.com/explore",
    "origin": "https://www.xiaohongshu.com",
    "protocol": "https:",
    "host": "www.xiaohongshu.com",
    "hostname": "www.xiaohongshu.com",
    "port": "",
    "pathname": "/explore",
    "search": "",
    "hash": ""
}
/*...*/

proxy_array = ['window', 'document', 'navigator', 'globalThis', 'global', 'screen', 'history', 'location', 'document.addEventListener', 'document.documentElement']

// get_enviroment(proxy_array);