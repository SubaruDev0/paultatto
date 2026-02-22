/**
 * main.js — Interacciones globales del sitio
 * Maneja: comportamiento al hacer scroll de navbar, menú móvil, animaciones (IntersectionObserver),
 * descarte de mensajes automático, y scroll suave para enlaces tipo ancla.
 */

; (function () {
    'use strict';

    // ─── Estado de navbar en scroll ─────────────────────────────────────────
    const header = document.getElementById('site-header');
    if (header) {
        const onScroll = () => {
            header.classList.toggle('scrolled', window.scrollY > 40);
        };
        window.addEventListener('scroll', onScroll, { passive: true });
        onScroll();
    }

    // ─── Menú hamburguesa en móvil ──────────────────────────────────────────
    const hamburgerBtn = document.getElementById('hamburger-btn');
    const mobileMenu = document.getElementById('mobile-menu');

    if (hamburgerBtn && mobileMenu) {
        hamburgerBtn.addEventListener('click', () => {
            const isOpen = hamburgerBtn.classList.toggle('is-open');
            mobileMenu.classList.toggle('is-open', isOpen);
            hamburgerBtn.setAttribute('aria-expanded', String(isOpen));
            mobileMenu.setAttribute('aria-hidden', String(!isOpen));
        });

        // Cerrar al hacer click en enlace
        mobileMenu.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                hamburgerBtn.classList.remove('is-open');
                mobileMenu.classList.remove('is-open');
                hamburgerBtn.setAttribute('aria-expanded', 'false');
                mobileMenu.setAttribute('aria-hidden', 'true');
            });
        });
    }

    // ─── Animaciones al hacer scroll ────────────────────────────────────────
    const animatedEls = document.querySelectorAll('[data-animate]');

    if (animatedEls.length > 0 && 'IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const delay = entry.target.dataset.delay || 0;
                    setTimeout(() => {
                        entry.target.classList.add('is-visible');
                    }, parseInt(delay, 10));
                    observer.unobserve(entry.target);
                }
            });
        }, {
            rootMargin: '0px 0px -60px 0px',
            threshold: 0.1,
        });

        animatedEls.forEach(el => observer.observe(el));
    } else {
        // Respaldo: mostrar todo de inmediato
        animatedEls.forEach(el => el.classList.add('is-visible'));
    }

    // ─── Ocultar mensaje automáticamente ────────────────────────────────────
    document.querySelectorAll('.message').forEach(msg => {
        // Ocultar tras 5 segundos
        setTimeout(() => msg.remove(), 5000);

        const closeBtn = msg.querySelector('.message-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => msg.remove());
        }
    });

    // ─── Scroll suave para anclas (si no tiene soporte nativo) ──────────────
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

})();
