const likeButton = document.querySelector('#like-button');
const likeCount = document.querySelector('#like-count');

if (likeButton) {
    likeButton.addEventListener('click', async () => {//await 函数必须和click有关
        const url = likeButton.dataset.url; // 这可以直接从data-url拿到url
        const response = await fetch(url);// JS主动向这个URL发一个http请求
        const data = await response.json();// 等待返回的json数据
        likeCount.textContent = data.likes;// 将json数据赋值给文本数据
    })
}

