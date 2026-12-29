/**
 * Shared layout for all topic pages (research, teaching, outreach).
 *
 * Each page lists its topics in its own js/load-<page>-topics.js and calls loadTopics([...]).
 * Markdown structure: # Title, ![image](path), description, ## List heading, then ### per entry.
 */

function loadTopics(TOPICS) {
    const topicsContainer = document.getElementById('research-topics-container');

    /**
     * Parse markdown content into structured sections
     */
    function parseMarkdownContent(markdown) {
        const htmlContent = marked.parse(markdown);
        const tempDiv = document.createElement('div');
        tempDiv.innerHTML = htmlContent;

        // Extract main title (H1)
        const titleElement = tempDiv.querySelector('h1');
        const title = titleElement ? titleElement.textContent : 'No Title';
        if (titleElement) titleElement.remove();

        // Extract main image
        const imageElement = tempDiv.querySelector('img');
        const imageUrl = imageElement ? imageElement.src : '';
        const imageAlt = imageElement ? imageElement.alt : '';
        if (imageElement) imageElement.parentElement.remove(); // Remove the paragraph containing the image

        // Extract description (content before the first H2)
        const listHeading = tempDiv.querySelector('h2');
        let description = '';

        if (listHeading) {
            // Get all nodes before that heading
            let currentNode = tempDiv.firstChild;
            const descriptionNodes = [];
            while (currentNode && currentNode !== listHeading) {
                descriptionNodes.push(currentNode.cloneNode(true));
                currentNode = currentNode.nextSibling;
            }
            const descDiv = document.createElement('div');
            descriptionNodes.forEach(node => descDiv.appendChild(node));
            description = descDiv.innerHTML;
        } else {
            description = tempDiv.innerHTML;
        }

        // Extract publications (H3 sections after the first H2)
        const publications = [];
        if (listHeading) {
            let currentNode = listHeading.nextSibling;
            let currentPub = null;

            while (currentNode) {
                if (currentNode.tagName === 'H3') {
                    if (currentPub) publications.push(currentPub);
                    currentPub = {
                        title: currentNode.textContent,
                        content: ''
                    };
                } else if (currentPub && currentNode.outerHTML) {
                    currentPub.content += currentNode.outerHTML;
                }
                currentNode = currentNode.nextSibling;
            }
            if (currentPub) publications.push(currentPub);
        }

        return {
            title,
            imageUrl,
            imageAlt,
            description,
            listTitle: listHeading ? listHeading.innerHTML.replace('Key Publications', 'Key Publications &amp; Work') : '',
            publications
        };
    }

    /**
     * Create HTML for a research topic section
     */
    function createTopicHTML(topic, content) {
        const {
            imageUrl,
            imageAlt,
            description,
            listTitle,
            publications
        } = content;

        let publicationsHTML = '';
        if (publications.length > 0) {
            publicationsHTML = publications.map(pub => `
                <div class="card mb-3">
                    <div class="card-body">
                        <h6 class="card-subtitle mb-2">${pub.title}</h6>
                        <div class="publication-details">
                            ${pub.content}
                        </div>
                    </div>
                </div>
            `).join('');
        }

        return `
            <div class="topic-section mb-5" id="${topic.id}">
                <div class="row">
                    <div class="col-12">
                        <div class="topic-header" style="border-left: 4px solid ${topic.color}; padding-left: 15px; margin-bottom: 20px;">
                            <h3 class="topic-title">
                                <i class="${topic.icon}" style="color: ${topic.color};"></i>
                                ${topic.title}
                            </h3>
                        </div>
                    </div>
                </div>
                <div class="row">
                    ${imageUrl ? `
                    <div class="col-md-5">
                        <div class="topic-image-container">
                            <img src="${imageUrl}" alt="${imageAlt}" class="img-fluid rounded shadow-sm" style="width: 100%; height: auto;">
                        </div>
                    </div>
                    ` : ''}
                    <div class="${imageUrl ? 'col-md-7' : 'col-12'}">
                        <div class="topic-description">
                            ${description}
                        </div>
                    </div>
                </div>
                ${publicationsHTML ? `
                <div class="row mt-4">
                    <div class="col-12">
                        <h5 style="color: ${topic.color};">${listTitle}</h5>
                        <div class="publications-container">
                            ${publicationsHTML}
                        </div>
                    </div>
                </div>
                ` : ''}
                <hr class="mt-5" style="border-color: ${topic.color}; opacity: 0.2;">
            </div>
        `;
    }

    /**
     * Load a single topic
     */
    async function loadTopic(topic) {
        try {
            const response = await fetch(topic.markdownFile);
            if (!response.ok) {
                throw new Error(`Failed to load ${topic.title}: ${response.status}`);
            }
            const markdown = await response.text();
            const content = parseMarkdownContent(markdown);
            return createTopicHTML(topic, content);
        } catch (error) {
            console.error(`Error loading topic ${topic.id}:`, error);
            return `
                <div class="alert alert-warning" role="alert">
                    <strong>Error loading ${topic.title}</strong>
                    <p>Please check if the markdown file exists at: ${topic.markdownFile}</p>
                </div>
            `;
        }
    }

    /**
     * Load all topics and display them
     */
    async function loadAllTopics() {
        try {
            const topicHTMLs = await Promise.all(TOPICS.map(topic => loadTopic(topic)));
            topicsContainer.innerHTML = topicHTMLs.join('');
        } catch (error) {
            console.error('Error loading topics:', error);
            topicsContainer.innerHTML = `
                <div class="alert alert-danger" role="alert">
                    <strong>Error loading topics</strong>
                    <p>There was a problem loading the content. Please try refreshing the page.</p>
                </div>
            `;
        }
    }

    // Create a navigation menu for topics
    function createTopicNavigation() {
        const navHTML = `
            <div class="row mb-4">
                <div class="col-12">
                    <div class="card">
                        <div class="card-body">
                            <h6 class="card-subtitle mb-3 text-muted">Jump to Topic:</h6>
                            <div class="topic-nav-buttons">
                                ${TOPICS.map(topic => `
                                    <a href="#${topic.id}" class="btn btn-outline-primary btn-sm mr-2 mb-2">
                                        <i class="${topic.icon}"></i> ${topic.title}
                                    </a>
                                `).join('')}
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        `;
        topicsContainer.insertAdjacentHTML('afterbegin', navHTML);
    }

    // Initialize
    loadAllTopics().then(() => {
        // Add navigation after content is loaded
        if (TOPICS.length > 1) createTopicNavigation();
    });
}
