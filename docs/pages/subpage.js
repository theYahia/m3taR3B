particlesJS('particles', {
	particles: {
		number: { value: 36, density: { enable: true, value_area: 800 } },
		color: { value: '#ffffff' },
		shape: { type: 'circle' },
		opacity: { value: 0.45, random: false },
		size: { value: 5, random: true },
		line_linked: { enable: true, distance: 150, color: '#ffffff', opacity: 0.35, width: 1 },
		move: { enable: true, speed: 4, direction: 'none', out_mode: 'out' },
	},
	interactivity: {
		detect_on: 'canvas',
		events: { onhover: { enable: true, mode: 'repulse' }, onclick: { enable: true, mode: 'push' }, resize: true },
		modes: { repulse: { distance: 160, duration: 0.4 }, push: { particles_nb: 3 } },
	},
	retina_detect: true,
});

$(function () {
	var $cursor = $('.cursor');
	$(window).on('mousemove', function (e) {
		gsap.to($cursor, { x: e.clientX, y: e.clientY, duration: 0.15 });
	});
	$('a, button').hover(
		function () { gsap.to($cursor, { scale: 1.35, opacity: 1, duration: 0.2 }); },
		function () { gsap.to($cursor, { scale: 1, opacity: 0.6, duration: 0.2 }); }
	);
});
