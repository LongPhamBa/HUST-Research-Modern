# HUST Research Modern 1.1

Bộ mẫu 16:9 cho báo cáo học thuật và tiến độ nghiên cứu. Hai tông Red và Blue dùng chung hệ bố cục. Red theo ảnh nền trong báo cáo HUST người dùng cung cấp. Blue chuyển màu họa tiết theo xanh navy của theme Beamer. Đây là bản tùy biến cho nghiên cứu, chưa được trường xác nhận là bộ mẫu chính thức.

## Bắt đầu với PowerPoint

1. Cài bốn tệp .ttf trong LaTeX/fonts nếu máy thiếu Lato hoặc thiếu dấu tiếng Việt. Trên Windows chọn cả bốn tệp, nhấn chuột phải và chọn Install. Mở lại PowerPoint.
2. Mở một bản .potx trong PowerPoint để tạo bài mới. Bản .pptx có cùng 16 trang nội dung mẫu để chỉnh trực tiếp. Lưu thành bản mới.
3. Dùng Home → New Slide hoặc Layout để chọn 20 bố cục. Mẫu 01–16 tương ứng từng trang minh họa. Bốn mẫu cuối dành cho nội dung tự do, biểu đồ, đa phương tiện và tiêu đề. Có thể xóa các trang ví dụ sau khi tạo trang mới. Dùng Reset để đưa ô nội dung về vị trí gốc. Với bảng có định dạng sẵn, nhân đôi trang 5 hoặc 12 và chỉnh ô trong Table Layout.
4. Chọn Change Picture để thay ảnh. Dùng Crop → Fit để giữ toàn bộ trục và chú giải. Trang 13 chứa hai ảnh tĩnh. Dùng Insert → Video với tệp thật khi trình chiếu video. Trang 14 giữ ảnh đồ thị gốc vì không có dữ liệu từng bước. Trang 11 dùng chữ chỉnh sửa được. Khi cần Equation gốc của Office hãy dùng Alt+=.
5. Muốn chỉnh khung đồng loạt, mở View → Slide Master. Chọn sẵn bản Red hoặc Blue khi bắt đầu vì nền bìa, màu ảnh và một số chữ dùng màu cố định. Đổi bảng màu trong Design không đổi toàn bộ họa tiết.

## Bắt đầu với LaTeX

Giữ cả thư mục LaTeX. Mở start.tex cho bài mới, Red.tex hoặc Blue.tex cho đủ 16 trang. Dùng XeLaTeX với TeX Live đầy đủ. Trên Overleaf có thể tải riêng ZIP chứa nội dung thư mục LaTeX và chọn tài liệu chính. Chạy hai lần để định vị lớp nền.

~~~sh
cd LaTeX
xelatex -interaction=nonstopmode -halt-on-error Red.tex
xelatex -interaction=nonstopmode -halt-on-error Red.tex
~~~

~~~tex
\documentclass[aspectratio=169,10pt]{beamer}
\usetheme[style=modern,color=blue]{HUST}
\begin{document}
\HRcover{Tên đề tài}{Chủ đề báo cáo}{Người trình bày}{Đơn vị}
\begin{HRslide}{01 / PHƯƠNG PHÁP}{Tiêu đề một dòng}{Nguồn, hình và trang}
  \HRpair[.62]{\HRimage{assets/image2.png}}{
    \HRheading{Đầu vào}Mô tả dữ liệu đầu vào.\par\medskip
    \HRheading{Đầu ra}Mô tả đại lượng cần dự đoán.}
\end{HRslide}
\HRclose{Thank you!}{}
\end{document}
~~~

- Đổi color=blue thành color=red để đổi màu. Các tệp mẫu chỉ rõ màu. Nếu bỏ màu, theme kế thừa mặc định Blue của gói cũ.
- Dùng \HRwelcome, \HRcover, \HRdivider, \HRclose cho trang nhận diện. Trang nội dung dùng HRslide hoặc frame chuẩn với \section và \frametitle. Dùng frame[fragile] chuẩn cho mã nguyên văn.
- \HRpair[.62]{trái}{phải} nhận tỉ lệ cột trái. \HRthree{A}{B}{C} chia ba cột. \HRpoint{số}{tên}{ý} và \HRmetric{giá trị}{ý nghĩa} tạo điểm nhấn. \HRmath{...} nhận biểu thức không kèm dấu dollar. \HRimage[4cm]{file} giữ tỉ lệ. \HRcaption{...} thêm chú thích.
- \renewcommand{\HRnumber}{\insertframenumber/\inserttotalframenumber} để hiện số trang trên tổng. Xem hust-modern.sty khi muốn điều chỉnh cỡ chữ. Modern tối ưu cho 16:9, 10pt và Lato. Các tùy chọn riêng của giao diện Classic xem [Classic.md](../LaTeX/Classic.md). Mặc định bỏ style hoặc chọn style=classic để tiếp tục dùng chế độ cũ. Không nạp hust-setup.tex nếu chỉ cần Modern. Tài liệu Classic có thể nhắc tới ảnh của đơn vị khác không có trong gói ban đầu.
- Các cảnh báo thay cỡ font toán phụ rất nhỏ của Computer Modern có thể xuất hiện. Kiểm tra Missing character, Overfull và bản PDF sau khi đổi nội dung.

## Giao bài cho AI agent

Giải nén cả bộ, mở đúng thư mục chứa AGENTS.md trong Codex hoặc cung cấp thư mục này cho agent cùng tài liệu của đề tài. Có thể giao việc như sau.

> Đọc AGENTS.md. Dùng HUST Research Modern Blue để soạn báo cáo từ các tài liệu đi kèm. Người nghe là nhóm nghiên cứu robotics. Trình bày trong 10 phút. Tập trung vào giả thiết, cơ chế và kết quả thực nghiệm. Mỗi số liệu cần có nguồn. Xuất PPTX chỉnh sửa được và mã Beamer. Kiểm tra cả hai bản PDF trước khi giao.

Agent/catalog.json mô tả trường bắt buộc và kích thước bảng. Agent/examples.json chứa đủ 16 ví dụ. Agent/brief.json là ví dụ sáu trang. Agent/tokens.json ghi thông số thiết kế tham chiếu. Công cụ Python dùng các slide mẫu và macro gốc, không cần API hay mô hình AI khi dựng tệp. Giữ nguyên thứ tự và nội dung khung của hai PPTX gốc trong PowerPoint khi dùng công cụ.

~~~sh
python -m pip install -r Agent/requirements.txt
python Agent/test.py
python Agent/build.py Agent/brief.json
python Agent/build.py Agent/brief.json --color Blue --out output/v1
~~~

Mở output/v1/deck.pptx và xuất output/v1/deck.pdf. Trong output/v1/LaTeX chạy XeLaTeX hai lần với main.tex. Trở về thư mục gốc và chạy lệnh sau.

~~~sh
python Agent/verify.py Agent/brief.json output/v1/deck.pdf output/v1/LaTeX/main.pdf
~~~

Dùng Python 3.10 trở lên. Chọn thư mục đầu ra chưa tồn tại. Kiểm tra tự động hỗ trợ 16 loại trang, ảnh PNG và hai cỡ bảng định sẵn. Trường math chứa mã TeX trực tiếp, chỉ dùng với đầu vào tin cậy. Công cụ không kiểm chứng nguồn hay đánh giá thẩm mỹ thay người đọc. Notes lưu trong ghi chú PowerPoint và chú thích mã TeX. Các tệp ví dụ giữ tên người trình bày từ ngữ cảnh dự án, hãy thay khi dùng cho người khác.

## Nguồn và phạm vi kiểm tra

- Ba báo cáo tiến độ ngày 12/03, 09/04 và 23/04/2026 cung cấp nhận diện HUST và ngữ cảnh ProjectXYaZ. Mẫu sử dụng hình giải mã OpenVLA-OFT và đồ thị Pi0 từ các báo cáo tháng 3 và tháng 4.
- PointZero_paper_reading.pptx cung cấp hình 1–3, số liệu bảng 2, hai khung hình video và cách trình bày kết quả. Các ví dụ dùng lại số liệu do người dùng cung cấp. Không xem chúng là kết quả thực nghiệm của người trình bày.
- theme.zip cung cấp mã Beamer, huy hiệu và màu thương hiệu. Lato đóng gói theo OFL 1.1, xem LaTeX/fonts/copyright. Tài nguyên gốc giữ quyền của chủ sở hữu.
- Đã kiểm tra kết xuất PPTX và POTX bằng LibreOffice Impress, Beamer bằng XeLaTeX. Chưa chạy PowerPoint trên Windows. Preview chứa bản PDF để kiểm tra khi máy thay thế font.
