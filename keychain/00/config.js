// All site content, local assets, and feature switches live here.
const SITE_CONFIG = {
  general: { pageTitle: 'My Special Someone', subtitle: 'In all the world, there is no heart for me like yours. In all the world, there is no love for you like mine.', footerText: 'Crafted with endless ❤️ for my one and only.' },
  anniversary: { enabled: true, label: 'Days of Love & Togetherness', startDate: '2023-02-14', showDays: true, showHours: true, showMinutes: true, showSeconds: true },
  letter: { enabled: true, greeting: 'Dearest Love,', paragraphs: [
    'In the symphony of life, your love is the melody that fills my heart with joy. From the moment our paths intertwined, every beat of my heart has played a song composed exclusively for you.',
    'You are the sunshine that brightens my darkest days and the moonlight that guides me through the night. Your laughter is the sweetest rhythm, and your touch, the most comforting harmony. In the canvas of my life, you are the most vibrant color.',
    'As we navigate the journey of life hand in hand, I am grateful for every shared smile, every whispered secret, and every silent understanding that binds us together. Your presence is not just a gift; it is a celebration of the extraordinary love we built.',
    'In your eyes, I find a home where I belong, and in your embrace, I discover a sanctuary of peace. With you, every single moment is a treasure, and every day is a brand new chapter written with the ink of our shared dreams.'
  ], closing: 'Forever Yours,', sender: 'Your Admirer ❤️' },
  gallery: { enabled: true, title: 'Captured Moments', subtitle: 'A collection of our favorite memories.', photos: [
    { image: 'assets/images/moment-1.jpg', caption: 'Sweet Smiles', alt: 'Our first memory' }, { image: 'assets/images/moment-2.jpg', caption: 'Hand in Hand', alt: 'A special moment' }, { image: 'assets/images/moment-3.jpg', caption: 'Forever & Always', alt: 'Together forever' }
  ] },
  secretNote: { enabled: true, title: 'A Little Secret Note', message: 'You are my favorite place to go when my mind searches for peace.', signature: '❤️ Always & Forever', closedText: 'Click to Open 💌' },
  reasons: { enabled: true, title: 'Reasons Why I Love You', items: [
    { icon: 'fa-star', title: 'Your Kind Heart', description: 'The effortless way you care for everyone around you inspires me every single day.' },
    { icon: 'fa-smile', title: 'Your Infectious Laugh', description: 'Hearing your laugh immediately turns my darkest moments into bright sunshine.' },
    { icon: 'fa-home', title: 'My Safe Haven', description: 'No matter where we are, being in your arms feels like coming home.' }
  ] },
  music: { enabled: true, autoplay: true, title: 'Our Song', artist: 'A song for us', source: 'assets/music/background.mp3', loop: true },
  effects: { floatingHearts: true, heartCount: 35, heartBurst: true, envelopeAnimation: true }
};
