# Rà quy tắc đọc manifest của VIMC, VOSCO và VINAFCO

Ngày 29-11-2026. Rà mã nguồn cục bộ sau bản vá tổng VIMC nhận `SOC.` và cặp `20GP` / `20DC`. Mỗi ca dưới đây dùng workbook tổng hợp qua `engine.process_manifest`, kiểm tra `session.validate()`, sau đó chạy luồng dựng dòng TOS hoặc xuất và đọc lại Excel. Phạm vi gồm chọn dòng/cột, gắn B/L, nhận diện container, SOC/COC, F/E và giá trị mặc định đi tới cổng xuất. Các ca mô phỏng chứng minh hành vi của code. Tần suất xuất hiện trong manifest thực chưa được đo.

## Sai dữ liệu hoặc mất dòng mà vẫn xuất được

| Ca | Nguồn và cách tái hiện | Kết quả hiện tại | Đối chứng và tiêu chí sửa |
|---|---|---|---|
| VOSCO – gộp nhầm hai B/L, đổi chủ hàng dòng trước | Dùng `scripts.create_samples.create_vosco`. Dòng 17 có B/L `VOSCO900001` ở F. Dòng 18 ghi `VOSCO900002` ở **G**, A/B là `(C)` / `SECOND RECEIVER`, K là `DEMU0000002/001235 20GP-C`, O là `STEEL`, S là `25 TONS`. | Excel ghi cả hai dòng dưới B/L đầu, cùng chủ hàng `SECOND RECEIVER`, số lượng mỗi dòng là 2. Không có issue. | Chỉ chuyển B/L thứ hai về F thì cả hai B/L và chủ hàng đều đúng, mỗi dòng có số lượng 1. Khi có dấu hiệu mở B/L mới ngoài vị trí dự kiến, cần giữ bằng chứng và chặn gộp nhầm. Xem `vosco/adapter.py:290`. |
| VOSCO – mất container | Giữ một dòng hợp lệ ở K. Thêm dòng thứ hai ở K với `CONTAINER ABCU1234568/001235 40HC-C`. Biến thể khác đặt `ABCU1234568/001235 40HC-C` ở M. Cả hai có mô tả và trọng lượng. | Mỗi workbook chỉ xuất một container. Dòng thiếu không có issue và không có dấu vết trong source fragments. | Cùng mã ở L tạo lỗi chặn `VOSCO_ADJACENT_CONTAINER_CANDIDATE`. Cần kiểm tra mã container trước khi bỏ dòng tiêu đề và nhận biết dòng chi tiết bị lệch khỏi vùng K/J/L. Xem `vosco/adapter.py:56`, `:83`, `:811`. |
| VIMC – nhận SOC trong lời ghi chú hoặc dòng tổng sai | Dòng chi tiết `CAIU6448632 123456 20DC 20 STEEL; TOTAL: 77X40RF, SOC. EMPTY`. Ca khác có ghi chú `FREIGHT COLLECT / NO SOC SURCHARGE` trước dòng chi tiết. | Cả hai cho xuất `SVM` mà không có issue. Ở ca đầu phần tổng còn lọt vào mô tả hàng, dù cả số lượng và kích cỡ đều sai. | Tổng riêng chỉ được áp dụng sau khi khớp số lượng, kích cỡ và phạm vi B/L. Cần giữ cùng điều kiện khi phần tổng nằm chung ô/dòng, và nhận diện câu văn có chữ SOC. Xem `vimc/parsers.py:219`, `vimc/adapter.py:145`, `:322`. |
| VIMC – bỏ qua mâu thuẫn về sở hữu/kích cỡ | Tiêu đề `COC LADEN` và chi tiết kết thúc bằng `STEEL SOC`. Ca khác có MARKS `ID/20GP/20RF` cùng tổng SOC và chi tiết khô 20 feet. | Ca đầu cho xuất `SVM`; ca sau bỏ tổng SOC rồi cho xuất `VMC`. Không có issue trong cả hai. | Khi hai cỡ nằm trên hai MARKS riêng, app phát hiện xung đột và chặn xuất. Cần giữ mọi mã, xác định phạm vi dấu sở hữu và đưa bằng chứng mâu thuẫn ra đối chiếu. Xem `vimc/parsers.py:157`, `vimc/adapter.py:322`, `:396`, `:490`. |
| VIMC và VINAFCO – dấu chấm làm đảo F/E | VIMC thử `CAIU6448632 123456 20RF 4 SOC. RF EMPTY`. VINAFCO thử `20DC`, mô tả `SOC. EMPTY`, gross `24 TONS`. | VIMC cho xuất F/SVM. Excel VINAFCO ghi F/SVF. Không có issue. Mã hãng vẫn được nhận đúng ở cả hai. | Bỏ đúng dấu chấm thì VIMC nhận E. VINAFCO nhận E và **chặn xuất** vì 24 tấn mâu thuẫn với khai rỗng. Cần giữ kiểm tra mâu thuẫn này. Dùng hàng hóa `EMPTY BOTTLES` làm đối chứng để tránh nhận nhầm rỗng. Xem `common.py:41`, `vimc/adapter.py:130`, `vinafco/adapter.py:473`. |
| VINAFCO – kiểm tra SOC/COC theo một chiều | Shipper `(S) SHIPPER COC`, detail có REMARKS `SOC`, 20DC, 25 tấn. | Xuất được `SVF` mà không có issue. | Đảo SOC/COC giữa hai ô thì xuất bị chặn bởi `VINAFCO_SOC_COC_CONFLICT`. Cần phân biệt nhãn sở hữu với chữ nằm trong tên công ty trước khi dùng dấu trong shipper. Xem `vinafco/adapter.py:706`, `:740`, `:771`. |
| Đọc Excel – mất số 0 đầu của seal | VINAFCO, ô seal chứa số Excel `123456`, định dạng `0000000;[Red]-0000000`. Phần định dạng số dương hiển thị `0123456`. | Excel xuất seal dạng chữ `123456`. Không có issue. | Cùng số và định dạng một phần `0000000` xuất đúng `0123456`. Reader dùng chung chỉ phục hồi số 0 khi toàn bộ chuỗi format khớp mẫu. Ca thực nghiệm dùng XLSX VINAFCO. Xem `common.py:234`, `vinafco/adapter.py:186`. |

Các đường dẫn adapter trong bảng tính từ `manifest_cleaner/carriers/`. Reader chung nằm ở `manifest_cleaner/common.py`.

## Cú pháp và bố cục cần đối chiếu

- **VIMC.** Dòng tổng `TOTAL: 01X20 GP, SOC.` ghép đúng với chi tiết `20DC`. Ngược lại, ngay trong chi tiết `CAIU6448632 123456 20 DC 20 STEEL`, parser chỉ lấy `20`, bỏ trống F/E và trọng lượng rồi chặn xuất. `20 GP` cũng vậy. Đây là ca có quy tắc nghiệp vụ đã được operator xác nhận. Dạng `S.O.C.` trong tổng hoặc `SOC LADEN.` có thể rơi về VMC và vẫn xuất. Cần đối chiếu phạm vi cú pháp này bằng mẫu hãng. Header đầu ở dòng 20 được nhận, dòng 21 bị chặn. Header lặp đổi vị trí cột bị bỏ qua và parser tiếp tục dùng vị trí cũ. Trong ca đã thử, lỗi thiếu F/E và trọng lượng chặn xuất. Xem `vimc/parsers.py:202`, `vimc/adapter.py:28`, `:122`, `:671`.
- **VOSCO.** Cột K ghi `DEMU0000001/001234 20GP-S` cho xuất SVC đúng. Với `20 GP-S` hoặc `20GP-S.`, parser đưa cả đuôi vào seal, thiếu kích cỡ và chặn xuất. Khi sửa cú pháp cần giữ nguyên seal gốc và dùng ngữ cảnh hậu tố của hãng. Xem `vosco/parsers.py:63`.
- **VINAFCO.** Adapter phát hiện tiêu đề lặp bị đổi vị trí cột hoặc đổi đơn vị, ghi các dòng phía sau là chưa đọc và chặn xuất. Mặc định VFC khi thiếu dấu SOC và các bảng quy đổi VTOS thuộc profile hãng. Việc thay đổi các quy tắc nghiệp vụ này cần có căn cứ riêng. Xem `vinafco/adapter.py:659` và `vinafco/profile.py`.

## Thứ tự sửa đề xuất

1. Giữ lại dòng VOSCO có mã container và chặn gộp B/L sai. Kiểm tra lại Excel theo bộ ba B/L, chủ hàng, số lượng, kể cả dòng đứng trước chỗ lệch cột.
2. Sửa nhận diện trạng thái và phạm vi nhãn SOC/COC ở VIMC và VINAFCO. Chạy cặp ca có/không có dấu chấm, mô tả hàng có chữ EMPTY, hai dấu sở hữu mâu thuẫn và tổng sai số lượng. Với trường hợp mâu thuẫn, giữ tọa độ nguồn và đưa dòng vào đối chiếu trước khi xuất.
3. Mở rộng cách ghi kích cỡ đã xác nhận tại dòng chi tiết, rồi kiểm tra seal và trọng lượng không bị dịch vị trí. Kiểm tra riêng việc giữ số 0 ở seal có định dạng Excel nhiều phần.

Các kết quả phía trên ghi nhận bản nguồn trước khi sửa ngày 29-11.

## Sửa và đối chiếu ngày 30-11-2026

Risk: R2
Worker: Three carrier implementation workers
Reviewer: Independent orchestrator for parsing and export, with local Vietnamese issue-title corrections

- **VOSCO.** File thử có B/L thứ hai ở G giữ đúng người nhận của dòng đầu và chặn xuất với tọa độ của B/L lệch. Đưa B/L về F cho xuất đúng hai vận đơn, hai chủ hàng và số lượng 1 mỗi dòng. Dòng có tiền tố `CONTAINER` ở K được giữ thành dòng cần đối chiếu. Chi tiết ở M có lỗi chặn kèm vị trí nguồn. Hậu tố `20 GP-S` và `20GP-S.` giữ đúng seal và mã khai thác.
- **VIMC.** Dòng chi tiết `20 DC` đọc đúng seal, kích cỡ và trọng lượng, kể cả khi MARKS hoặc tổng dùng `20GP`. Khai `SOC. RF EMPTY` cho E/SVM. Câu `NO SOC SURCHARGE` giữ VMC. Mâu thuẫn SOC/COC, MARKS khai hai cỡ khác nhau hoặc tổng sai nằm ngay sau mô tả đều đưa ra đối chiếu. Tổng gồm nhiều cỡ khớp theo số lượng từng cỡ. Kiểm thử có cả trường hợp cùng tổng số nhưng hoán đổi số lượng giữa hai cỡ. Khi header đổi vị trí, parser cập nhật mapping và giữ các ứng viên xuất hiện trước header đầy đủ.
- **VINAFCO và reader Excel.** Xung đột giữa nhãn sở hữu của shipper và chi tiết được chặn theo cả hai chiều. Mô tả `SOC. EMPTY` với gross 24 tấn báo mâu thuẫn F/E. Hai cột seal đều xuất đúng chuỗi `0123456` khi số lưu trong Excel là 123456 với mặt nạ bảy chữ số. Thử cả XLSX và BIFF8 do Excel Save As tạo. Excel thêm dấu escape vào phần định dạng số âm của BIFF8; kiểm tra lại bằng cách mở Excel đầu ra và mở lại JSON.
- **Kiểm độc lập.** 12 workbook tổng hợp qua đường xử lý của app, cổng xuất và đọc lại tệp xuất cho những ca được phép. Ba workbook demo của ba hãng giữ nguyên bảng dữ liệu và danh sách vấn đề. Chạy lại MB2640S cho 152 dòng, 8 B/L, 1 SOC / 151 COC, 0 lỗi và 0 cảnh báo. Đối chiếu toàn bộ 47 cột với bản xuất đã kiểm ngày 29-11, mở lại phiên review và kiểm SHA-256 workbook nguồn.

Bộ test cuối đạt 372/372. EXE tại `dist/1.2.7-carrier-parser/ManifestCleaner.exe`, SHA-256 `a8684f1227fe6238d7fbb90fd8857db98b4fe7fe76ba660d1c997393ae7c116a`. Đã so sánh bytecode đóng gói với mã nguồn và chạy lại các ca đối chiếu bằng module từ EXE. Trên giao diện Windows, mẫu VOSCO có B/L lệch sang G hiển thị đủ hai cont, giữ đúng chủ hàng đầu tiên và báo hai lỗi chặn. Nghiệm thu import TOS tại Cảng vẫn mở.
