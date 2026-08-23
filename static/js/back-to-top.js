const backToTopButton = document.querySelector("#back-to-top");

if (backToTopButton) {// 遵循css提供样式，js改变状态
    window.addEventListener("scroll", function() {
        if (window.scrollY > 300) {
            backToTopButton.classList.add('visible')
        } else {
            backToTopButton.classList.remove('visible')
        }
    });

    backToTopButton.addEventListener("click", function() {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
};