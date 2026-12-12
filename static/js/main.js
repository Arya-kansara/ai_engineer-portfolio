/* ==========================================================================
   Public Portfolio Interactive Behaviors
   ========================================================================== */
(function () {
    "use strict";

    // ----------------------------------------------------------------------
    // Theme Toggle
    // ----------------------------------------------------------------------
    const themeToggleBtn = document.getElementById("themeToggle");
    const sunIcon = document.getElementById("themeIconSun");
    const moonIcon = document.getElementById("themeIconMoon");

    function updateThemeIcons(theme) {
        if (!sunIcon || !moonIcon) return;
        if (theme === "light") {
            sunIcon.style.display = "none";
            moonIcon.style.display = "block";
        } else {
            sunIcon.style.display = "block";
            moonIcon.style.display = "none";
        }
    }

    const currentTheme = document.documentElement.getAttribute("data-theme") || "dark";
    updateThemeIcons(currentTheme);

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener("click", () => {
            const existing = document.documentElement.getAttribute("data-theme") || "dark";
            const next = existing === "dark" ? "light" : "dark";
            document.documentElement.setAttribute("data-theme", next);
            localStorage.setItem("portfolio-theme", next);
            updateThemeIcons(next);
        });
    }

    // ----------------------------------------------------------------------
    // Navbar Scroll & Mobile Drawer
    // ----------------------------------------------------------------------
    const navbar = document.getElementById("navbar");
    const mobileToggle = document.getElementById("mobileMenuToggle");
    const mobileDrawer = document.getElementById("mobileDrawer");

    window.addEventListener(
        "scroll",
        () => {
            if (!navbar) return;
            navbar.classList.toggle("scrolled", window.scrollY > 12);
        },
        { passive: true }
    );

    if (mobileToggle && mobileDrawer) {
        mobileToggle.addEventListener("click", () => {
            const isOpen = mobileDrawer.classList.toggle("open");
            mobileToggle.setAttribute("aria-expanded", String(isOpen));
        });

        mobileDrawer.querySelectorAll("a").forEach((link) => {
            link.addEventListener("click", () => {
                mobileDrawer.classList.remove("open");
                mobileToggle.setAttribute("aria-expanded", "false");
            });
        });
    }

    // ----------------------------------------------------------------------
    // Scroll Reveal
    // ----------------------------------------------------------------------
    const revealEls = document.querySelectorAll(".reveal");
    if ("IntersectionObserver" in window && revealEls.length > 0) {
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("visible");
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.08 }
        );
        revealEls.forEach((el) => observer.observe(el));
    } else {
        revealEls.forEach((el) => el.classList.add("visible"));
    }

    // ----------------------------------------------------------------------
    // Featured AI Projects Filtering & Search
    // ----------------------------------------------------------------------
    const filterButtons = document.querySelectorAll(".filter-btn");
    const searchInput = document.getElementById("projectSearch");
    const featuredCards = Array.from(document.querySelectorAll(".project-card.featured-ai"));
    const resultCountEl = document.getElementById("projectsResultCount");
    const emptyFilterEl = document.getElementById("projectsFilterEmpty");

    let activeCategory = "all";

    function applyProjectFilters() {
        if (featuredCards.length === 0) return;
        const query = (searchInput ? searchInput.value : "").trim().toLowerCase();
        let visibleCount = 0;

        featuredCards.forEach((card) => {
            const filterKey = card.dataset.filterKey || "";
            const searchable = (card.dataset.search || "").toLowerCase();
            const matchesCategory = activeCategory === "all" || filterKey === activeCategory;
            const matchesQuery = !query || searchable.includes(query);
            const show = matchesCategory && matchesQuery;

            card.style.display = show ? "flex" : "none";
            if (show) visibleCount += 1;
        });

        if (resultCountEl) {
            resultCountEl.textContent = `Showing ${visibleCount} of ${featuredCards.length} AI projects`;
        }
        if (emptyFilterEl) {
            emptyFilterEl.style.display = visibleCount === 0 ? "block" : "none";
        }
    }

    filterButtons.forEach((btn) => {
        btn.addEventListener("click", () => {
            filterButtons.forEach((b) => b.classList.remove("active"));
            btn.classList.add("active");
            activeCategory = btn.dataset.category || "all";
            applyProjectFilters();
        });
    });

    if (searchInput) {
        searchInput.addEventListener("input", applyProjectFilters);
    }

    // ----------------------------------------------------------------------
    // Project Details Modal (Populated from embedded JSON map)
    // ----------------------------------------------------------------------
    const modalBackdrop = document.getElementById("projectModal");
    const modalCloseBtn = document.getElementById("projectModalClose");
    const projectsDataEl = document.getElementById("projectsJsonData");
    let projectsBySlug = {};

    if (projectsDataEl) {
        try {
            const list = JSON.parse(projectsDataEl.textContent || "[]");
            list.forEach((item) => {
                if (item && item.slug) {
                    projectsBySlug[item.slug] = item;
                }
            });
        } catch (_err) {
            projectsBySlug = {};
        }
    }

    function openProjectModal(slug) {
        const project = projectsBySlug[slug];
        if (!modalBackdrop || !project) return;

        document.getElementById("modalProjectCategory").textContent = project.category || "";
        document.getElementById("modalProjectStatus").textContent = project.status || "";
        document.getElementById("modalProjectTitle").textContent = project.title || "";
        document.getElementById("modalProjectOverview").textContent = project.overview || project.short_description || "";
        document.getElementById("modalProjectProblem").textContent = project.problem_statement || "";
        document.getElementById("modalProjectSolution").textContent = project.solution || "";
        document.getElementById("modalProjectImplementation").textContent = project.implementation_details || "";

        const featuresList = document.getElementById("modalProjectFeatures");
        featuresList.innerHTML = "";
        (project.features || []).forEach((feat) => {
            const li = document.createElement("li");
            li.textContent = feat;
            featuresList.appendChild(li);
        });

        const techContainer = document.getElementById("modalProjectTech");
        techContainer.innerHTML = "";
        (project.technologies || []).forEach((tech) => {
            const span = document.createElement("span");
            span.className = "tech-tag";
            span.textContent = tech;
            techContainer.appendChild(span);
        });

        const githubLink = document.getElementById("modalProjectGithub");
        const demoLink = document.getElementById("modalProjectDemo");
        const pageLink = document.getElementById("modalProjectPageLink");

        if (project.github_url) {
            githubLink.href = project.github_url;
            githubLink.style.display = "inline-flex";
        } else {
            githubLink.style.display = "none";
        }

        if (project.live_demo_url) {
            demoLink.href = project.live_demo_url;
            demoLink.style.display = "inline-flex";
        } else {
            demoLink.style.display = "none";
        }

        if (pageLink) {
            pageLink.href = `/projects/${encodeURIComponent(project.slug)}`;
        }

        modalBackdrop.classList.add("open");
        modalBackdrop.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
    }

    function closeProjectModal() {
        if (!modalBackdrop) return;
        modalBackdrop.classList.remove("open");
        modalBackdrop.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
    }

    document.querySelectorAll(".open-project-modal").forEach((btn) => {
        btn.addEventListener("click", () => {
            openProjectModal(btn.dataset.slug);
        });
    });

    if (modalCloseBtn) {
        modalCloseBtn.addEventListener("click", closeProjectModal);
    }

    if (modalBackdrop) {
        modalBackdrop.addEventListener("click", (e) => {
            if (e.target === modalBackdrop) closeProjectModal();
        });
    }

    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") closeProjectModal();
    });

    // ----------------------------------------------------------------------
    // Copy Email Button
    // ----------------------------------------------------------------------
    const copyEmailBtn = document.getElementById("copyEmailBtn");
    if (copyEmailBtn) {
        copyEmailBtn.addEventListener("click", async () => {
            const email = copyEmailBtn.dataset.email || "";
            if (!email || !navigator.clipboard) return;
            try {
                await navigator.clipboard.writeText(email);
                const original = copyEmailBtn.textContent;
                copyEmailBtn.textContent = "Copied!";
                setTimeout(() => {
                    copyEmailBtn.textContent = original;
                }, 1800);
            } catch (_err) {
                // Ignore clipboard permission denial
            }
        });
    }

    // ----------------------------------------------------------------------
    // Back to Top
    // ----------------------------------------------------------------------
    const backToTopBtn = document.getElementById("backToTop");
    if (backToTopBtn) {
        backToTopBtn.addEventListener("click", () => {
            window.scrollTo({ top: 0, behavior: "smooth" });
        });
    }
})();
