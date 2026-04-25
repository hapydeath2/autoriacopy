document.addEventListener('DOMContentLoaded', function() {
    const wishlistModal = document.getElementById('wishlist-modal');
    const wishlistBtn = document.getElementById('wishlist-btn');
    const profileModal = document.getElementById('profile-modal');
    const profileBtn = document.getElementById('profile-btn');
    const isAuthenticated = {{ user.is_authenticated|yesno:"true,false" }};

    if (wishlistBtn) {
        wishlistBtn.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            wishlistModal.style.display = 'block';
        });
    }

    if (profileBtn) {
        profileBtn.addEventListener('click', function(e) {
            if (!isAuthenticated) {
                e.preventDefault();
                e.stopPropagation();
                profileModal.style.display = 'block';
            }
        });
    }

    document.querySelectorAll('.close-btn, .close-profile-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const modal = btn.closest('.modal');
            if (modal) modal.style.display = 'none';
        });
    });

    window.addEventListener('click', function(e) {
        if (e.target.classList.contains('modal')) {
            e.target.style.display = 'none';
        }
    });
});
