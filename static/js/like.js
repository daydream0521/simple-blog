const likeButton = document.querySelector('#like-button');

if (likeButton) {
    likeButton.addEventListener('click', async () => {//await 函数必须和click有关
        const url = likeButton.dataset.url; // 这可以直接从data-url拿到url
        const csrfToken = document.querySelector('[name="csrfmiddlewaretoken"]').value;

        try {
            const response = await fetch(url, {
                method: 'post',
                headers: { // 需要携带请求头——这个是默认的请求头
                    "X-CSRFToken": csrfToken,
                }
            });// JS主动向这个URL发一个http请求

            if(!response.ok) {// 后端返回的statu状态码是否正常
                throw new Error(
                    '请求失败！'
                );
            }
            const data = await response.json();// 等待返回的json数据

            const likeCount = document.querySelector('#like-count');
            likeCount.textContent = data.likes;// 将json数据赋值给文本数据
        }
        catch (error) {
            console.error(error);
        }
    })
}

