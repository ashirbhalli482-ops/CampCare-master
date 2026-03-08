// ----------------- Nav ------------------
window.addEventListener('scroll', function () {
  const header = document.querySelector('.header');
  const scrollPosition = window.scrollY;
  const mybtn = document.querySelector('.mybtn');
  const heading = document.querySelector('.heading');
  const dis_non = document.querySelector('.dis-non');
  const mytext = document.querySelector('.mytext');

  if (scrollPosition > 5) {
      header.classList.add('scroll');
      mybtn.classList.add('btnUpdate');
      heading.classList.add('headUpdate');
      dis_non.classList.add('disUpdate');
      mytext.classList.add('textUpdate');
  } else {
      header.classList.remove('scroll');
      mybtn.classList.remove('btnUpdate');
      heading.classList.remove('headUpdate');
      dis_non.classList.remove('disUpdate');
      mytext.classList.remove('textUpdate');
  }
});
// ------------- Accordion -----------
$(document).ready(function() {
  $('.accordion-header').click(function() {
    var accordionItem = $(this).parent('.accordion-item');
    if (accordionItem.hasClass('active')) {
      accordionItem.removeClass('active');
      $(this).find('i').removeClass('bi-dash-circle').addClass('bi-plus-circle');
      accordionItem.children('.accordion-content').slideUp('slow');
    } else {
      $('.accordion-item.active').removeClass('active');
      $('.accordion-item').children('.accordion-content').slideUp('slow');
      $('.accordion-header i').removeClass('bi-dash-circle').addClass('bi-plus-circle');
      accordionItem.addClass('active');
      $(this).find('i').removeClass('bi-plus-circle').addClass('bi-dash-circle');
      accordionItem.children('.accordion-content').slideDown('slow');
    }
  });
});
// --------------- switch button --------------

$(document).ready(function() {
  $('.toggle-switch input').on('change', function() {
    var $checkbox = $(this);
    var $onText = $checkbox.siblings('.on-text');
    var $offText = $checkbox.siblings('.off-text');
    if ($checkbox.is(':checked')) {
      $onText.css('display', 'block');
      $offText.css('display', 'none');
    } else {
      $onText.css('display', 'none');
      $offText.css('display', 'block');
    }
  });
});

// ---------------Nav Dropdown type ----------
$(document).ready(function(){
  $(".notify").click(function(){
    $(".notification").toggle();
  });
});

// ---------------- slider-----------

$('.main-slide').slick({
    dots: true,
    autoplay: false,
    arrows: false,
    infinite: true,
    speed: 300,
    slidesToShow: 1,
    slidesToScroll: 1,
  });

  $('.main-slide2').slick({
    dots: false,
    autoplay: false,
    arrows: false,
    infinite: true,
    speed: 300,
    slidesToShow: 1,
    slidesToScroll: 1,
  });
// ------------------
$(document).ready(function() {
  $('.chk').change(function() {
    if ($(this).is(':checked')) {
      $('.myForm').show();
    } else {
      $('.myForm').hide();
    }
  });
});
