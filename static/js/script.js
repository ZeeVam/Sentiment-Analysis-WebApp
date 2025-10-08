document.addEventListener('DOMContentLoaded', function() {
    const titleElement = document.querySelector('h1');
    if (titleElement) {
        const text = titleElement.innerText;
        titleElement.innerText = '';
        let i = 0;
        function typeWriter() {
            if (i < text.length) {
                titleElement.innerHTML += text.charAt(i);
                i++;
                setTimeout(typeWriter, 75);
            }
        }
        typeWriter();
    }
});