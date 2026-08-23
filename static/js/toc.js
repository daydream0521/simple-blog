const headings = document.querySelectorAll(
    ".markdown-body h1,.markdown-body h2,.markdown-body h3,.markdown-body h4,.markdown-body h5"
);

const tocLinks = document.querySelectorAll(
    '.toc-sidebar a'
);
console.log(headings);
console.log(tocLinks);

function updateToc() {
    // console.log(window.scrollY);
    let currentId = "";

    // 持续监听当前标题的ID
    headings.forEach(heading => {
        const rect = heading.getBoundingClientRect();

        if (rect.top <= 120 ){
            currentId = heading.id;
        }
    })
    // 遍历link，如果link对应Id和currentId一致的话就加上样式
    tocLinks.forEach(link => {
        link.classList.remove('active');

        if (link.getAttribute('href') === `#${currentId}`) {
            link.classList.add('active');
        }
    })
}
window.addEventListener('scroll',updateToc);

updateToc();
