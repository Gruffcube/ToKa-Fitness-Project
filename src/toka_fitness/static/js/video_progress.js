const video = document.getElementById('segment-video');
let syncInterval = null;

if (0 < window.videoProgress) {
    video.currentTime = window.videoProgress;
}


function sendProgress () {
    fetch('/api/video-progress',
        {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                video_progress: video.currentTime,
                segment_id: window.segmentId,
            })
        }).catch(err => console.error('Sync failed:', err));
    }

if (window.userId != null) {
    video.addEventListener('play', () => {
      syncInterval = setInterval(sendProgress, 5000);
    });


    video.addEventListener('pause', () => {
      clearInterval(syncInterval);
      sendProgress();
    });

    video.addEventListener('ended', () => {
      clearInterval(syncInterval);
      sendProgress();
    });
}