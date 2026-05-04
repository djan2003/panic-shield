document.addEventListener('DOMContentLoaded', () => {
    const panicCircle = document.querySelector('.panic-circle');
    const keywordTag = document.querySelector('.keyword-tag');

    panicCircle.addEventListener('click', () => {
        // Visual feedback for clicking the panic button
        keywordTag.textContent = "ACTIVATED!";
        keywordTag.style.background = "#ff5f56";
        keywordTag.style.color = "white";

        document.body.style.transition = "filter 0.1s";
        document.body.style.filter = "invert(1)";
        
        setTimeout(() => {
            document.body.style.filter = "invert(0)";
            keywordTag.textContent = "Panic!";
            keywordTag.style.background = "white";
            keywordTag.style.color = "black";
        }, 300);
    });

    // Smooth scroll
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });
});
