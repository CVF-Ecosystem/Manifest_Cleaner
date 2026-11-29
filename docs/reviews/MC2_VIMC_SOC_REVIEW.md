# Đối chiếu nhận diện SOC trong dòng tổng VIMC

Risk: R2
Worker: Implementation worker (Sol 6.2 Medium)
Reviewer: Orchestrator, độc lập với người sửa bộ đọc

Ngày 29-11-2026. Phạm vi MC51 và MC54 trong [work order tương thích](../work_orders/WO_MC_LEGACY_COMPAT.md). Quy tắc lấy mã khai thác chỉ áp dụng trong B/L có bằng chứng về số lượng, kích cỡ và vị trí dòng tổng. Tệp nghiệp vụ và kết quả xuất dùng để kiểm ở máy phát triển.

## Activation

Đối chiếu Core pin `5e31218cb0942839d075a324f8696e84b004d7ee` cho thấy chỉ mã băm manifest lệch khỏi receipt. Khôi phục BOM UTF-8 tái tạo đúng mã băm cũ và giữ nội dung JSON. Reviewer activation độc lập (Terra 6.1 High) kiểm lại nguyên nhân và phạm vi. Doctor đạt 29/29 và trusted pre-dispatch đạt 7/7 với packet hiện hữu.

## Quy tắc đọc của bản sửa đầu

Dòng tổng một kích cỡ chấp nhận dấu phẩy trước SOC/COC và trạng thái F/E có thể vắng mặt. App kiểm một dòng tổng duy nhất đứng sau đủ số container chi tiết không trùng. Nếu dòng tổng ghi `20GP` và chi tiết ghi `20DC`, MARKS riêng phải ghi đúng container với `20GP`. App dùng dấu SOC để xuất mã `SVM` và giữ căn cứ từ ô nguồn trong phiên đối chiếu.

## Kiểm thử

- Worker chạy 57 test VIMC. Các ca mới kiểm dấu phẩy, F/E có và không có trong dòng tổng, vị trí và nguyên văn căn cứ, B/L liền kề, số lượng sai, dòng tổng đứng trước chi tiết, MARKS thiếu hoặc mâu thuẫn và hai dòng tổng cạnh tranh.
- Reviewer chạy lại bản cuối trên manifest `.xls` được báo lỗi. Giữ 152 container và 8 B/L. SOC/COC đổi từ `0 / 152` thành `1 / 151`. Trong toàn bộ dữ liệu xuất, một ô Hãng khai thác đổi `VMC` thành `SVM`. Lỗi chặn và cảnh báo đều bằng 0.
- Kiểm trực tiếp `.xlsx` xuất bằng app xác nhận Table `Sheet1`, `A1:AU153`, 47 cột, gồm cột trống `Column1`. Mở lại JSON đối chiếu giữ mã `SVM` và nguyên văn, sheet, dòng, cột và dòng con của ô làm căn cứ.
- Đối chiếu ba mẫu VIMC của repo cho cùng số liệu và trường nghiệp vụ so với baseline. SHA-256 workbook nguồn giữ đúng giá trị trước khi kiểm.
- Trusted worker-return đạt 7/7 và reviewer-fast đạt 8/8. Các kết quả trên áp dụng cho luồng cục bộ, còn kiểm thử nhập trên TOS thuộc checkpoint nghiệp vụ.

## Bản EXE kiểm tại máy phát triển

- Toàn bộ 352 test đạt với Python 3.13.12. Dựng bằng spec một file hiện có và PyInstaller 6.22.3 vào `dist/1.2.7-vimc-soc/ManifestCleaner.exe`.
- Reviewer mở đúng EXE trong thư mục mới, chọn VIMC, mở workbook gốc và xem thẻ `1 / 151`. Sau khi bấm xuất trong EXE, đối chiếu đủ 152 dòng trong Excel với kết quả từ mã nguồn. Giá trị khớp trên toàn bảng, container SOC xuất `SVM` và JSON của bản EXE mở lại được. Cửa sổ EXE đóng bình thường.
- SHA-256 adapter `290427029e4f69162512e956f180c82e1a7c9f6f28c70b9a87a286024c5ba3a6`.
- SHA-256 test VIMC `01ed13e60858c28751ad896932ac183a667bda52b4d456deeab0c22326f942d2`.
- SHA-256 EXE `7a38d3cf2a73acaf6064903033e4bde388fa6dda2735a7197c15ae6174a937a9`.

Tranche ở REVIEW với bản sửa và EXE cục bộ. Nghiệm thu trên máy Cảng và import TOS vẫn thuộc checkpoint nghiệp vụ hiện có.

## Đính chính về kích cỡ khô 20 feet và dấu chấm

Operator xác nhận `20GP` và `20DC` cùng chỉ container khô 20 feet, đồng thời chỉ ra trường hợp `SOC.`. Bộ đọc đối chiếu hai mã theo cả hai chiều trong dòng tổng. Các cách ghi `20 DC` và `20'GP` được tiếp nhận trong dòng tổng. MARKS có thể vắng ở dòng chi tiết có trọng lượng. Nếu MARKS có kích cỡ mâu thuẫn, app giữ điều kiện đối chiếu. Kích cỡ khai báo trên từng dòng, F/E và nguyên văn dòng tổng vẫn có trong dữ liệu đối chiếu.

Ca tổng hợp `TOTAL: 01X20GP, SOC.` với dòng chi tiết `20DC` và không có MARKS xuất `SVM`. Ca ngược với dòng tổng `20 DC` cũng xuất `SVM`. Dòng tổng `20RF` vẫn không khớp. Tổng rỗng chỉ có MARKS cần `EMPTY` và đúng số lượng. Worker đạt 60 test VIMC. Reviewer chạy lại workbook nghiệp vụ, đối chiếu đủ 152 dòng cho cùng kết quả xuất 47 cột và đối chiếu ba workbook mẫu VIMC với baseline.

- Toàn bộ 355 test đạt. Trusted pre-dispatch, worker-return và reviewer-fast lần lượt đạt 7/7, 7/7 và 8/8.
- EXE một file mới ở `dist/1.2.7-vimc-soc-alias/ManifestCleaner.exe`. Reviewer mở mẫu tổng hợp qua giao diện, xuất Excel 47 cột và kiểm ba mã `SVM`, `SVM`, `VMC` theo thứ tự các ca. JSON đối chiếu giữ dấu chấm trong hai dòng tổng có căn cứ.
- SHA-256 adapter `335c3687a9040239fb59fdffbb61ac8a2797d081eb7d1a556fc858e56360e60d`.
- SHA-256 test VIMC `f15534fdc97a8503c8564092f5d52439116be24071d874634bdd32fc04f89f64`.
- SHA-256 EXE `bf682e9becb6a5b82201dd18f87b569c9cb02af62efa86f156c7da6217d03885`.
