// ==========================================
// Portfolio JavaScript
// Anzar Portfolio
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    // ==========================================
    // Navbar Scroll Effect
    // ==========================================

    const navbar = document.querySelector(".custom-navbar");

    window.addEventListener("scroll", function () {

        if (window.scrollY > 40) {

            navbar.classList.add("navbar-scrolled");

        } else {

            navbar.classList.remove("navbar-scrolled");

        }

    });


    // ==========================================
    // Smooth Scroll
    // ==========================================

    document.querySelectorAll('a[href^="#"]').forEach(anchor => {

        anchor.addEventListener("click", function (e) {

            e.preventDefault();

            const target = document.querySelector(this.getAttribute("href"));

            if (target) {

                target.scrollIntoView({

                    behavior: "smooth"

                });

            }

        });

    });


    // ==========================================
    // Counter Animation
    // ==========================================

    const counters = document.querySelectorAll(".stat-card h2");

    const speed = 80;

    function startCounter(counter) {

        const target = parseInt(counter.innerText);

        let count = 0;

        const update = () => {

            const increment = Math.ceil(target / speed);

            if (count < target) {

                count += increment;

                counter.innerText = count + "+";

                requestAnimationFrame(update);

            } else {

                if (counter.innerText.includes("%")) {

                    counter.innerText = "100%";

                }

                else {

                    counter.innerText = target + "+";

                }

            }

        };

        update();

    }


    const observer = new IntersectionObserver(entries => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                startCounter(entry.target);

                observer.unobserve(entry.target);

            }

        });

    }, {

        threshold: .6

    });


    counters.forEach(counter => {

        observer.observe(counter);

    });


    // ==========================================
    // Reveal Animation
    // ==========================================

    const reveals = document.querySelectorAll("section,.stat-card");

    const revealObserver = new IntersectionObserver(entries => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                entry.target.classList.add("show");

            }

        });

    }, {

        threshold: .15

    });


    reveals.forEach(item => {

        item.classList.add("hidden");

        revealObserver.observe(item);

    });


    // ==========================================
    // Typing Animation
    // ==========================================

    const title = document.querySelector(".hero-title span");

    if (title) {

        const text = title.innerText;

        title.innerText = "";

        let i = 0;

        function typing() {

            if (i < text.length) {

                title.innerHTML += text.charAt(i);

                i++;

                setTimeout(typing, 120);

            }

        }

        typing();

    }


    // ==========================================
    // Floating Mouse Effect
    // ==========================================

    const heroImage = document.querySelector(".profile-wrapper");

    document.addEventListener("mousemove", function (e) {

        if (!heroImage) return;

        const x = (window.innerWidth / 2 - e.pageX) / 50;

        const y = (window.innerHeight / 2 - e.pageY) / 50;

        heroImage.style.transform = `rotateY(${-x}deg) rotateX(${y}deg)`;

    });


});