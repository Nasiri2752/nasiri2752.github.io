/* رفتارهای مشترک همه‌ی صفحه‌ها. محتوای صفحه در HTML ساخته شده است؛ این فایل فقط پخش ویدیو، گالری، فرم و آمار را اضافه می‌کند. */
(function(){
  var L = document.documentElement.lang === 'en' ? 'en' : 'fa';
  var T = {
    fa: {close:'بستن', prev:'قبلی', next:'بعدی', send:'ارسال پیام', sending:'در حال ارسال…',
         ok:'پیام شما ارسال شد. به‌زودی پاسخ می‌دهم.', err:'ارسال انجام نشد. لطفاً دوباره تلاش کنید یا از ایمیل استفاده کنید.', net:'ارسال انجام نشد. اتصال اینترنت را بررسی کنید.'},
    en: {close:'Close', prev:'Previous', next:'Next', send:'Send message', sending:'Sending…',
         ok:"Your message was sent. I'll reply soon.", err:'Sending failed. Please try again or use email.', net:'Sending failed. Please check your connection.'}
  }[L];
  function fmt(n){ return L === 'en' ? String(n) : String(n).replace(/\d/g, function(d){ return '۰۱۲۳۴۵۶۷۸۹'[d]; }); }

  /* آمار کلیک‌ها — دانلود فایل‌ها و لینک‌های بیرونی را «Enhanced measurement» خود گوگل ثبت می‌کند */
  window.track = function(name, params){ try{ gtag('event', name, params || {}); }catch(e){} };
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a,button'); if(!a) return;
    var card = a.closest('.m-card');
    if(card){
      var act = a.closest('.m-gal') ? 'gallery' : a.classList.contains('m-more') ? 'more' : a.tagName === 'BUTTON' ? 'play' : 'open';
      track('media_click', {label: card.getAttribute('data-id') || '', action: act});
      return;
    }
    var pc = a.closest('[data-project]');
    if(pc){ track('project_open', {label: pc.getAttribute('data-project'), place: a.getAttribute('data-place') || 'page'}); return; }
    var svc = a.closest('[data-service]');
    if(svc){ track('service_click', {label: svc.getAttribute('data-service')}); }
    var href = a.getAttribute('href') || '';
    if(a.classList.contains('lang-sw')) track('lang_switch', {label: href});
    else if(href.indexOf('tel:') === 0) track('contact_click', {label: 'phone'});
    else if(href.indexOf('mailto:') === 0) track('contact_click', {label: 'email'});
    else if(a.hasAttribute('data-contact')) track('contact_click', {label: a.getAttribute('data-contact')});
    else if(a.closest('.menu')) track('nav_click', {label: href, place: 'menu'});
    else if(href.charAt(0) === '#' && href.length > 1) track('nav_click', {label: href.slice(1), place: 'page'});
  }, true);

  /* آمار پخش ویدیوهای خود سایت */
  document.querySelectorAll('video[data-id]').forEach(function(v){
    v.addEventListener('play', function(){ document.querySelectorAll('video[data-id]').forEach(function(other){ if(other !== v) other.pause(); }); });
    var sent = false;
    v.addEventListener('play', function(){ if(!sent){ sent = true; track('video_play', {label: v.getAttribute('data-id')}); } });
  });

  /* نمایش تدریجی بخش‌ها */
  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
    }, {threshold: 0.12});
    document.querySelectorAll('.reveal').forEach(function(el, i){ el.style.transitionDelay = (i % 3 * 0.08) + 's'; io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function(el){ el.classList.add('in'); });
  }

  /* اسکرول نرم به بخش‌های همین صفحه */
  document.querySelectorAll('a[href^="#"]').forEach(function(a){
    a.addEventListener('click', function(e){
      var t = document.getElementById(a.getAttribute('href').slice(1)); if(!t) return;
      e.preventDefault();
      var y = t.getBoundingClientRect().top + window.pageYOffset - document.querySelector('nav').offsetHeight - 12;
      window.scrollTo({top: y, behavior: 'smooth'});
    });
  });

  // The poster remains a normal detail link without dialog support.
  document.querySelectorAll('[data-watch]').forEach(function(link){
    if (!window.HTMLDialogElement) return;
    link.setAttribute('aria-haspopup','dialog');
    link.addEventListener('click',function(e){
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      var card = link.closest('.m-card');
      var dlg = document.createElement('dialog');
      dlg.className = 'media-viewer';
      dlg.setAttribute('aria-labelledby','watch-title');
      dlg.innerHTML = '<header><h2 id="watch-title"></h2><button type="button" autofocus>×</button></header><div class="m-vid"></div>';
      var title = card.querySelector('h3').textContent;
      dlg.querySelector('h2').textContent = title;
      var close = dlg.querySelector('button');
      close.setAttribute('aria-label',T.close);
      close.onclick = function(){ dlg.close(); };
      dlg.onclick = function(ev){ if (ev.target === dlg) dlg.close(); };
      dlg.onclose = function(){ dlg.remove(); link.focus({preventScroll:true}); };
      var stage = dlg.querySelector('.m-vid');
      var actions = card.querySelector('.m-actions').cloneNode(true);
      if (link.dataset.embed) {
        var frame = document.createElement('iframe');
        frame.title = title;
        frame.allow = 'autoplay; fullscreen; picture-in-picture';
        frame.allowFullscreen = true;
        frame.src = link.dataset.embed + '?autoplay=true';
        stage.appendChild(frame);
      } else {
        var source = actions.querySelector('.m-more').cloneNode(true);
        source.className = 'm-play';
        var badge = document.createElement('span');
        badge.className = 'm-ext';
        badge.textContent = source.textContent;
        source.replaceChildren(link.querySelector('img').cloneNode(),badge);
        stage.appendChild(source);
      }
      dlg.appendChild(actions);
      document.body.appendChild(dlg);
      dlg.showModal();
    });
  });

  /* گالری تصاویر (کارت‌های رسانه و صفحه‌ی پروژه‌ها): هر دکمه با data-full، در گروه data-lb */
  var lb, list = [], idx = 0;
  function show(i){
    idx = (i + list.length) % list.length;
    lb.querySelector('img').src = list[idx].src; lb.querySelector('img').alt = list[idx].alt || '';
    lb.querySelector('.lb-c').textContent = (list[idx].alt ? list[idx].alt + ' — ' : '') + fmt(idx + 1) + ' / ' + fmt(list.length);
  }
  function close(){ lb.classList.remove('show'); document.body.style.overflow = ''; }
  function open(items, i){
    if(!lb){
      lb = document.createElement('div'); lb.className = 'm-lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
      lb.innerHTML = '<img alt=""><button type="button" class="lb-x" aria-label="' + T.close + '">×</button>'
        + '<button type="button" class="lb-p" aria-label="' + T.prev + '">' + (L === 'en' ? '‹' : '›') + '</button>'
        + '<button type="button" class="lb-n" aria-label="' + T.next + '">' + (L === 'en' ? '›' : '‹') + '</button><div class="lb-c"></div>';
      lb.onclick = function(e){ if(e.target === lb) close(); };
      lb.querySelector('.lb-x').onclick = close;
      lb.querySelector('.lb-p').onclick = function(){ show(idx - 1); };
      lb.querySelector('.lb-n').onclick = function(){ show(idx + 1); };
      document.addEventListener('keydown', function(e){
        if(!lb.classList.contains('show')) return;
        if(e.key === 'Escape') close();
        else if(e.key === 'ArrowRight') show(idx + (L === 'en' ? 1 : -1));
        else if(e.key === 'ArrowLeft') show(idx + (L === 'en' ? -1 : 1));
      });
      document.body.appendChild(lb);
    }
    list = items; show(i); lb.classList.add('show'); document.body.style.overflow = 'hidden'; lb.querySelector('.lb-x').focus();
  }
  document.querySelectorAll('[data-lb]').forEach(function(g){
    var btns = Array.prototype.slice.call(g.querySelectorAll('button[data-full]'));
    var seen = [], items = [];
    btns.forEach(function(b){ var s = b.getAttribute('data-full'); if(seen.indexOf(s) < 0){ seen.push(s); items.push({src: s, alt: b.getAttribute('data-alt') || ''}); } });
    btns.forEach(function(b){ b.addEventListener('click', function(){ open(items, seen.indexOf(b.getAttribute('data-full'))); }); });
  });

  /* فرم تماس (Formspree) بدون رفرش صفحه */
  var cform = document.getElementById('contactForm');
  if(cform){
    cform.addEventListener('submit', function(e){
      e.preventDefault();
      var status = document.getElementById('cfStatus'), btn = cform.querySelector('.cf-btn');
      status.textContent = ''; status.className = 'cf-status';
      btn.disabled = true; btn.textContent = T.sending;
      fetch(cform.action, {method: 'POST', body: new FormData(cform), headers: {'Accept': 'application/json'}})
        .then(function(res){
          if(res.ok){ track('contact_form_sent'); cform.reset(); status.textContent = T.ok; status.className = 'cf-status ok'; }
          else { status.textContent = T.err; status.className = 'cf-status err'; }
        })
        .catch(function(){ status.textContent = T.net; status.className = 'cf-status err'; })
        .then(function(){ btn.disabled = false; btn.textContent = T.send; });
    });
  }
})();

document.querySelectorAll('.rig-gallery').forEach(function(gallery){
  var video = gallery.querySelector('video');
  var buttons = gallery.querySelectorAll('.rig-options button');
  if ('IntersectionObserver' in window) {
    video.autoplay = false;
    var resume = true;
    new IntersectionObserver(function(entries){
      if (video.hidden) return;
      if (entries[entries.length - 1].isIntersecting) {
        if (resume) video.play().catch(function(){ /* Native controls remain available. */ });
      } else {
        resume = !video.paused || video.currentTime === 0;
        video.pause();
      }
    }).observe(gallery);
  }
  buttons.forEach(function(button, index){
    button.addEventListener('click', function(){
      var motion = index === 1;
      gallery.querySelector('.main').hidden = motion;
      gallery.querySelector('.cap').hidden = video.hidden = !motion;
      buttons.forEach(function(item){ item.setAttribute('aria-pressed', String(item === button)); });
      if (motion) video.play().catch(function(){ /* Native controls remain available. */ });
      else video.pause();
    });
  });
});

document.querySelectorAll('.rig-spotlight video[loop]').forEach(function(video){
  var banner = video.closest('.rig-spotlight');
  var watch = banner.querySelector('.watch-talk');
  if (watch) {
    watch.addEventListener('click', function(event){
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      var talk = banner.querySelector('#english-talk');
      video.pause();
      video.hidden = true;
      talk.hidden = false;
      talk.focus({preventScroll:true});
      talk.play().catch(function(){ /* Native controls remain available. */ });
    });
  }
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var resume = true;
  function play(){ if (!video.hidden) video.play().catch(function(){ /* Native controls remain available. */ }); }
  if (!('IntersectionObserver' in window)) return play();
  new IntersectionObserver(function(entries){
    if (entries[entries.length - 1].isIntersecting) {
      if (resume) play();
    } else {
      resume = !video.paused || video.currentTime === 0;
      video.pause();
    }
  }).observe(video);
});

document.querySelectorAll('.motion-gallery').forEach(function(gallery){
  var panels = gallery.querySelector('.motion-stage').children;
  var choices = gallery.querySelectorAll('.thumbs button');
  var caption = gallery.querySelector('.cap');
  var active = panels[0];
  function play(){
    if (active.tagName === 'VIDEO') active.play().catch(function(){ /* Native controls remain available. */ });
  }
  choices.forEach(function(button, index){
    button.addEventListener('click', function(){
      if (active.tagName === 'VIDEO') active.pause();
      active.hidden = true;
      active = panels[index];
      active.hidden = false;
      choices.forEach(function(item){ item.setAttribute('aria-pressed', String(item === button)); });
      caption.textContent = button.getAttribute('aria-label');
      play();
    });
  });
  if ('IntersectionObserver' in window) {
    var resume = true;
    active.autoplay = false;
    new IntersectionObserver(function(entries){
      if (active.tagName !== 'VIDEO') return;
      if (entries[entries.length - 1].isIntersecting) {
        if (resume) play();
      } else {
        resume = !active.paused || active.currentTime === 0;
        active.pause();
      }
    }).observe(gallery);
  }
});

// Keep the short previews unobstructed while retaining keyboard playback controls.
document.querySelectorAll('.rig-spotlight video[loop], .motion-stage video').forEach(function(video){
  var toggle = document.createElement('button');
  var fa = document.documentElement.lang === 'fa';
  toggle.type = 'button';
  toggle.className = 'loop-toggle';
  function sync(){
    toggle.classList.toggle('is-paused', video.paused);
    toggle.setAttribute('aria-label', video.paused ? (fa ? 'پخش' : 'Play') : (fa ? 'مکث' : 'Pause'));
  }
  toggle.onclick = function(){
    if (video.paused) video.play().catch(function(){ video.controls = true; toggle.hidden = true; });
    else video.pause();
  };
  video.controls = false;
  video.addEventListener('play', sync);
  video.addEventListener('pause', sync);
  video.parentElement.appendChild(toggle);
  var update = function(){ toggle.hidden = video.hidden; };
  new MutationObserver(update).observe(video, {attributes:true, attributeFilter:['hidden']});
  sync();
  update();
});
