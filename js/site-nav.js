// Links between the sub-pages of a tab. To add a page, list it here and include this script in it.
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
    const here = location.pathname.split('/').slice(-2).join('/');
    const tab = Object.keys(TABS).find(name => here in TABS[name]);
    if (!tab) return;

    const links = Object.entries(TABS[tab]).map(([page, title]) => page === here ?
        `<a href="../${page}" class="btn btn-primary btn-sm m-1" aria-current="page" style="color: #fff !important;">${title}</a>` :
        `<a href="../${page}" class="btn btn-outline-primary btn-sm m-1">${title}</a>`).join('');
    // A div, not <nav>: main.js selects every nav element as the top bar.
    const html = `<div id="tab-nav" class="container text-center pt-4" role="navigation" aria-label="${tab} pages">${links}</div>`;

    const hero = document.querySelector('.intro');
    if (hero) hero.insertAdjacentHTML('afterend', html);
    else document.querySelector('.blog-post-section').insertAdjacentHTML('afterbegin', html);
})();
