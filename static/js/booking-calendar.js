/**
 * booking-calendar.js — Calendario interactivo para Paso 2
 * Requiere dependencias desde la plantilla.
 */

; (function () {
    'use strict';

    const calGrid = document.getElementById('cal-grid');
    const monthLabel = document.getElementById('cal-month-label');
    const prevBtn = document.getElementById('cal-prev');
    const nextBtn = document.getElementById('cal-next');
    const slotsGrid = document.getElementById('slots-grid');
    const slotsHint = document.getElementById('slots-hint');
    const confirmBtn = document.getElementById('confirm-slot-btn');
    const bookingPriceValue = document.getElementById('booking-price-value');

    if (!calGrid) return;

    // Estado
    let currentDate = new Date();
    let selectedDate = INITIAL_SELECTED_DATE || null;
    let selectedSlot = null;
    const availableSet = new Set(AVAILABLE_DATES);

    const MONTHS_ES = [
        'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
        'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre'
    ];

    function renderCalendar(year, month) {
        calGrid.innerHTML = '';
        monthLabel.textContent = `${MONTHS_ES[month]} ${year}`;

        // Primer día del mes (ajuste de Lunes=0)
        const firstDay = new Date(year, month, 1).getDay();
        const startCol = (firstDay === 0) ? 6 : firstDay - 1;
        const daysInMonth = new Date(year, month + 1, 0).getDate();
        const today = new Date();
        today.setHours(0, 0, 0, 0);

        // Celdas vacías antes del primer día
        for (let i = 0; i < startCol; i++) {
            calGrid.appendChild(Object.assign(document.createElement('div'), { className: 'calendar-day calendar-day--empty' }));
        }

        for (let d = 1; d <= daysInMonth; d++) {
            const dayEl = document.createElement('button');
            const thisDate = new Date(year, month, d);
            thisDate.setHours(0, 0, 0, 0);

            // Formato como AAAA-MM-DD
            const isoDate = `${year}-${String(month + 1).padStart(2, '0')}-${String(d).padStart(2, '0')}`;

            dayEl.className = 'calendar-day';
            dayEl.textContent = d;
            dayEl.type = 'button';

            if (thisDate < today) {
                dayEl.classList.add('past');
                dayEl.disabled = true;
            } else if (availableSet.has(isoDate)) {
                dayEl.classList.add('available');
                if (isoDate === selectedDate) dayEl.classList.add('selected');
                dayEl.addEventListener('click', () => selectDate(isoDate, dayEl));
            } else {
                dayEl.classList.add('unavailable');
                dayEl.disabled = true;
            }

            calGrid.appendChild(dayEl);
        }
    }

    function selectDate(isoDate, dayEl) {
        // Limpiar selección previa
        document.querySelectorAll('.calendar-day.selected').forEach(el => el.classList.remove('selected'));
        dayEl.classList.add('selected');
        selectedDate = isoDate;
        selectedSlot = null;
        confirmBtn.style.display = 'none';
        fetchSlots(isoDate);
    }

    function fetchSlots(isoDate) {
        slotsGrid.innerHTML = '<div style="color:var(--color-text-muted);font-size:.85rem;">Cargando horarios…</div>';
        slotsHint.style.display = 'none';

        fetch(`${SLOTS_URL}?service=${SERVICE_SLUG}&date=${isoDate}`)
            .then(r => r.json())
            .then(data => {
                slotsGrid.innerHTML = '';
                if (bookingPriceValue && typeof data.price_for_date === 'number') {
                    bookingPriceValue.textContent = formatCLP(data.price_for_date);
                }
                if (!data.slots || data.slots.length === 0) {
                    slotsGrid.innerHTML = '<p style="color:var(--color-text-muted);font-size:.85rem;">No hay horarios disponibles para esta fecha.</p>';
                    return;
                }
                data.slots.forEach(slot => {
                    const btn = document.createElement('button');
                    btn.type = 'button';
                    btn.className = 'slot-btn';
                    btn.textContent = slot;
                    btn.addEventListener('click', () => selectSlot(slot, btn));
                    slotsGrid.appendChild(btn);
                });
            })
            .catch(() => {
                slotsGrid.innerHTML = '<p style="color:var(--color-error);font-size:.85rem;">Error al cargar horarios. Intenta de nuevo.</p>';
            });
    }

    function formatCLP(amount) {
        return '$' + parseInt(amount, 10).toLocaleString('es-CL');
    }

    function selectSlot(slot, btn) {
        document.querySelectorAll('.slot-btn.selected').forEach(el => el.classList.remove('selected'));
        btn.classList.add('selected');
        selectedSlot = slot;
        confirmBtn.style.display = 'flex';
        confirmBtn.href = `${STEP3_URL}?date=${selectedDate}&time=${encodeURIComponent(slot)}`;
    }

    // Navegación
    prevBtn.addEventListener('click', () => {
        currentDate.setMonth(currentDate.getMonth() - 1);
        renderCalendar(currentDate.getFullYear(), currentDate.getMonth());
    });

    nextBtn.addEventListener('click', () => {
        currentDate.setMonth(currentDate.getMonth() + 1);
        renderCalendar(currentDate.getFullYear(), currentDate.getMonth());
    });

    // Si viene fecha preseleccionada, abrir ese mes.
    if (selectedDate) {
        const [y, m] = selectedDate.split('-').map(Number);
        if (!Number.isNaN(y) && !Number.isNaN(m)) {
            currentDate = new Date(y, m - 1, 1);
        }
    }

    // Render inicial
    renderCalendar(currentDate.getFullYear(), currentDate.getMonth());
    if (selectedDate) {
        fetchSlots(selectedDate);
    }

})();
