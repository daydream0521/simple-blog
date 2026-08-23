const codeBlocks = document.querySelectorAll('.codehilite,.highlight');

codeBlocks.forEach((block) => {
    const button = document.createElement('button')

    button.textContent = '复制'
    button.className = 'copy-code-button'

    button.addEventListener('click',async () =>{
        const code = block.querySelector('pre').innerText; // 注意是class pre标签，使用innerText避免把html也复制进来

        try {
            await navigator.clipboard.writeText(code);
            button.textContent = '已复制';

            setTimeout(() =>{
                button.textContent = '复制';
            },1500)
        } catch (error) {
            button.textContent = '复制失败';
            console.error(error);
        }
    })
    block.prepend(button);
})