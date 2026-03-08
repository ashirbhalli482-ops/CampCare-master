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
