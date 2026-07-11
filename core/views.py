from django.shortcuts import render, redirect
from datetime import datetime

def index(request):
    if request.method == 'POST':
        event_name = request.POST.get('event_name')
        datetime_input = request.POST.get('datetime_input') # Chuỗi dạng DD/MM/YYYY HH:MM từ input text (Flatpickr)
        
        if datetime_input:
            try:
                # Parse định dạng ngày giờ DD/MM/YYYY HH:MM từ Flatpickr gửi lên
                parsed_dt = datetime.strptime(datetime_input, '%d/%m/%Y %H:%M')
                
                # Lưu thông tin tạm thời vào session để truyền sang trang thứ 2
                request.session['event_name'] = event_name
                request.session['raw_datetime'] = datetime_input
                # Định dạng hiển thị ngày/tháng/năm giờ:phút
                request.session['parsed_datetime'] = parsed_dt.strftime('%d/%m/%Y %H:%M')
                return redirect('success')
            except ValueError:
                # Bỏ qua nếu định dạng không khớp hoặc có lỗi phân tích
                pass
            
    return render(request, 'core/index.html')

def success(request):
    # Lấy thông tin từ session
    event_name = request.session.get('event_name', 'Chưa xác định')
    raw_datetime = request.session.get('raw_datetime', 'Chưa xác định')
    parsed_datetime = request.session.get('parsed_datetime', 'Chưa xác định')
    
    context = {
        'event_name': event_name,
        'raw_datetime': raw_datetime,
        'parsed_datetime': parsed_datetime,
    }
    return render(request, 'core/success.html', context)
