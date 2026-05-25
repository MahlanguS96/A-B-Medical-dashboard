const ctx = document.getElementById('revenueChart');

new Chart(ctx, {
    type: 'bar',

    data: {
        labels: ['Jan','Feb','Mar','Apr','May','Jun'],

        datasets: [{
            label: 'Revenue',

            data: [120000,190000,170000,250000,210000,300000]
        }]
    }
});