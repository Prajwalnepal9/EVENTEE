document.querySelectorAll('img').forEach((image) => {
    image.addEventListener('error', () => {
        image.style.display = 'none';
    });
});

const themeToggle = document.querySelector('#theme-toggle');

if (themeToggle) {
    const root = document.documentElement;

    const updateThemeToggle = () => {
        const isDark = root.dataset.theme === 'dark';
        themeToggle.textContent = isDark ? 'Light mode' : 'Dark mode';
        themeToggle.setAttribute('aria-label', `Switch to ${isDark ? 'light' : 'dark'} mode`);
        themeToggle.setAttribute('aria-pressed', String(isDark));
    };

    updateThemeToggle();

    themeToggle.addEventListener('click', () => {
        const isDark = root.dataset.theme !== 'dark';
        root.dataset.theme = isDark ? 'dark' : 'light';
        localStorage.setItem('theme', root.dataset.theme);
        updateThemeToggle();
    });
}
