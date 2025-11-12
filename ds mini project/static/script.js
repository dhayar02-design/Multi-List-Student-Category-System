// Main page navigation
function navigateToCategory(category) {
    // Add click sound effect (optional)
    playClickSound();
    
    // Navigate to category page
    window.location.href = `/${category}`;
}

function playClickSound() {
    // Create audio context for retro beep sound
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
    oscillator.type = 'square';
    
    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.1);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + 0.1);
}

// Add keyboard navigation
document.addEventListener('keydown', function(event) {
    switch(event.key) {
        case '1':
            navigateToCategory('sports');
            break;
        case '2':
            navigateToCategory('cultural');
            break;
        case '3':
            navigateToCategory('academics');
            break;
        case 'Escape':
            if(confirm('Exit STUDENT-SYS?')) {
                window.close();
            }
            break;
    }
});

// Add retro loading effect
window.addEventListener('load', function() {
    document.body.style.opacity = '0';
    document.body.style.transition = 'opacity 0.5s';
    
    setTimeout(() => {
        document.body.style.opacity = '1';
    }, 100);
});