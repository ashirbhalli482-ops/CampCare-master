    // ----------responsive sidebar--------
    $(document).ready(function () {
        $(".togg-btn").click(function () {
            $(".sidebar").css("display", "block");
        });
    });

    $(document).ready(function () {
        $(".cross-icon").click(function () {
            $(".sidebar").css("display", "none");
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
// ---------------- Read more and less ---------
$(document).ready(function(){
  $(".read-more").click(function(){
    $(this).prev().toggle();
    $(this).siblings('.draft').toggle();
    if($(this).text()=='more'){
     $(this).text('less');
    }
    else{
     $(this).text('more');
    }
  });
 });
