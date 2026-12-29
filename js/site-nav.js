// Topic navigation: dropdown menus in the top bar, plus a row of buttons on each topic page.
// To add a page, list it here and include this script in it.
(function () {
    const TABS = {
        Research: {
            'work/NuclearAstro.html': 'Nuclear Astrophysics',
            'work/NuclearStructure.html': 'Nuclear Structure',
            'work/Computation.html': 'Computational Physics',
            'work/MachineLearning.html': 'Machine Learning'
        },
        Teaching: {
            'work/Physics.html': 'Physics',
            'work/Mathematics.html': 'Mathematics',
            'work/ComputerScience.html': 'Programming'
        },
        Blogs: {
            'blogs/sample-travel-post.html': 'Travel',
            'blogs/sample-til-post.html': 'Today I Learned',
            'blogs/sample-mzks-post.html': 'Meri Zindagi ka Safar'
        },
        Outreach: {
            'outreach/PublicLectures.html': 'Public Talks',
            'outreach/Mentorship.html': 'Mentorship',
            'outreach/ScienceWriting.html': 'Science Writing',
            'outreach/OpenSource.html': 'Open Source'
        }
    };
    const ANCHORS = { Research: '#research', Teaching: '#teaching', Blogs: '#blog', Outreach: '#outreach' };
    const root = new URL('..', document.currentScript.src).href;
    const here = location.pathname.split('/').slice(-2).join('/');
    const link = (page, title, css) =>
        `<a href="${root}${page}" class="${css}"${page === here ? ' aria-current="page"' : ''}>${title}</a>`;

    // Dropdown menus (hover or keyboard focus; styled in css/style-sky-blue.css)
    for (const [tab, pages] of Object.entries(TABS)) {
        const top = document.querySelector(`#mainNav .nav-link[href$="${ANCHORS[tab]}"]`);
        if (!top) continue;
        top.parentElement.classList.add('has-tab-menu');
        top.insertAdjacentHTML('afterend', `<div class="tab-menu">${
            Object.entries(pages).map(([page, title]) => link(page, title, 'tab-menu-link')).join('')}</div>`);
    }

    // Buttons for the other topics of the current tab
    const tab = Object.keys(TABS).find(name => here in TABS[name]);
    if (!tab) return;
    const buttons = Object.entries(TABS[tab]).map(([page, title]) =>
        link(page, title, `btn m-1 ${page === here ? 'btn-primary' : 'btn-outline-primary'}`)).join('');
    // A div, not <nav>: main.js selects every nav element as the top bar.
    const html = `<div id="tab-nav" class="container text-center pt-4" role="navigation" aria-label="${tab} pages">${buttons}</div>`;

    const hero = document.querySelector('.intro');
    if (hero) hero.insertAdjacentHTML('afterend', html);
    else document.querySelector('.blog-post-section').insertAdjacentHTML('afterbegin', html);
})();
