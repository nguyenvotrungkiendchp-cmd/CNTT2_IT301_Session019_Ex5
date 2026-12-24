from len_xe import boarding_order


def test_tron_hai_danh_sach():
    app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]
    counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]

    assert boarding_order(app, counter) == [
        "V512", "V108", "V430", "V220", "V601", "V305"
    ]


def test_cung_gio_uu_tien_app():
    app = [("07:05", "V512")]
    counter = [("07:05", "V108")]

    assert boarding_order(app, counter) == ["V512", "V108"]


def test_hai_danh_sach_rong():
    assert boarding_order([], []) == []


def test_app_rong():
    counter = [("07:05", "V108"), ("07:40", "V220")]

    assert boarding_order([], counter) == ["V108", "V220"]


def test_quay_rong():
    app = [("07:05", "V512"), ("07:20", "V430")]

    assert boarding_order(app, []) == ["V512", "V430"]


def test_khong_lam_thay_doi_danh_sach_goc():
    app = [("07:05", "V512"), ("07:20", "V430")]
    counter = [("07:05", "V108"), ("07:40", "V220")]
    app_goc = app.copy()
    counter_goc = counter.copy()

    boarding_order(app, counter)

    assert app == app_goc
    assert counter == counter_goc
