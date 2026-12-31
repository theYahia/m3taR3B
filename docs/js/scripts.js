let mobBg = document.getElementsByClassName('mobile-menu')[0];
let mobList = document.getElementsByClassName('mobile-list')[0];

function myFunction(x) {
	x.classList.toggle('change');
	if (mobBg.style.height === '100vh') {
		mobBg.style.height = '0';
		mobList.style.display = 'none';
		setTimeout(() => {
			mobList.style.opacity = '0';
		}, 600);
	} else {
		mobBg.style.height = '100vh';
		mobList.style.display = 'flex';
		setTimeout(() => {
			mobList.style.opacity = '1';
		}, 0);
	}
}

