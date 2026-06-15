(async function(){
  // Wait for THREE.js to be available
  let retries = 0;
  while (typeof THREE === 'undefined' && retries < 100) {
    await new Promise(r => setTimeout(r, 50));
    retries++;
  }
  
  if (typeof THREE === 'undefined') {
    console.error('THREE.js failed to load');
    document.getElementById('overlay').innerText = 'ERROR: THREE.js failed to load';
    return;
  }
  
  let scene, camera, renderer;
  
  // Initialize Three.js scene
  function initScene(){
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x1a1a1a);
    camera = new THREE.PerspectiveCamera(75, window.innerWidth/window.innerHeight, 0.1, 1000);
    renderer = new THREE.WebGLRenderer({antialias:true});
    renderer.setSize(window.innerWidth, window.innerHeight);
    document.body.appendChild(renderer.domElement);
    
    const gridHelper = new THREE.GridHelper(50, 50);
    scene.add(gridHelper);
    
    const axesHelper = new THREE.AxesHelper(10);
    scene.add(axesHelper);
    
    camera.position.z = 30;
    camera.position.y = 10;
  }
  
  // Load and render ticks data
  async function renderTicks(){
    try {
      const res = await fetch('/api/data');
      const json = await res.json();
      const data = json.data || [];
      
      data.forEach((d, i)=>{
        const y = d.price - 100;
        const x = i * 1.2 - (data.length/2);
        const size = Math.max(0.1, Math.log1p(d.volume)/3);
        const color = d.side === 'buy' ? 0x00ff00 : 0xff0000;
        
        const geom = new THREE.SphereGeometry(size, 6, 6);
        const mat = new THREE.MeshBasicMaterial({color});
        const m = new THREE.Mesh(geom, mat);
        m.position.set(x, y, 0);
        scene.add(m);
      });
    } catch(e) {
      console.error('Error loading ticks:', e);
    }
  }
  
  // Load and render order flow data
  async function renderOrderFlow(){
    try {
      const res = await fetch('/api/order-flow/snapshot');
      const json = await res.json();
      
      if (!json.aggregates) return;
      
      json.aggregates.forEach((agg, i)=>{
        const x = agg.price_level - 101.5;
        const buySize = Math.max(0.1, Math.log1p(agg.buy_volume)/2);
        const sellSize = Math.max(0.1, Math.log1p(agg.sell_volume)/2);
        
        // Buy volume (green, positive X)
        const buyGeom = new THREE.BoxGeometry(buySize*0.5, 0.2, 0.2);
        const buyMat = new THREE.MeshBasicMaterial({color: 0x00ff00});
        const buyBox = new THREE.Mesh(buyGeom, buyMat);
        buyBox.position.set(x, 5, 0);
        scene.add(buyBox);
        
        // Sell volume (red, negative X)
        const sellGeom = new THREE.BoxGeometry(sellSize*0.5, 0.2, 0.2);
        const sellMat = new THREE.MeshBasicMaterial({color: 0xff0000});
        const sellBox = new THREE.Mesh(sellGeom, sellMat);
        sellBox.position.set(x, -5, 0);
        scene.add(sellBox);
      });
      
      // Show imbalance info
      const info = document.createElement('div');
      info.style.position = 'absolute';
      info.style.top = '60px';
      info.style.left = '10px';
      info.style.color = '#fff';
      info.style.fontFamily = 'monospace';
      info.style.fontSize = '12px';
      info.style.zIndex = '10';
      info.innerHTML = `<b>Order Flow</b><br/>
        Imbalance: ${(json.order_imbalance * 100).toFixed(2)}%<br/>
        Buy Vol: ${json.total_buy_volume.toFixed(0)}<br/>
        Sell Vol: ${json.total_sell_volume.toFixed(0)}<br/>
        Spread: ${json.bid_ask_spread.toFixed(4)}`;
      document.body.appendChild(info);
      
    } catch(e) {
      console.error('Error loading order flow:', e);
    }
  }
  
  // Animation loop
  function animate(){
    requestAnimationFrame(animate);
    renderer.render(scene, camera);
  }
  
  // Main
  initScene();
  await renderTicks();
  await renderOrderFlow();
  animate();
  
  // Add overlay
  const overlay = document.querySelector('#overlay');
  if(overlay) overlay.innerText = '3D Hub — Order Flow Visualization';
})();
