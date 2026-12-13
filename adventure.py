"""Luật phiêu lưu, độc lập với giao diện. Học sinh có thể sửa tên và lời kể."""
from content import MODES, make_questions, Progress
import random

WORLDS = {
 1: ('Đảo Cầu Vồng', 'Cùng cú Happy tìm 10 mảnh cầu vồng bị gió cuốn đi.', 'Nhà thám hiểm cầu vồng', ['Cổng sắc màu','Cầu số đếm','Rừng thú nhỏ','Vườn trái cây','Kho báu trường học','Phòng gương','Thung lũng hình khối','Đồng cỏ diệu kỳ','Làng chào hỏi','Núi đối lập']),
 2: ('Làng Hạnh Phúc', 'Giúp dân làng chuẩn bị một ngày hội bằng những từ tiếng Anh.', 'Người bạn của làng', ['Ngôi nhà yêu thương','Xưởng đồ chơi','Quán ăn vui vẻ','Ngôi nhà bí mật','Cửa hàng sắc màu','Sân chơi năng động','Khu rừng hoang dã','Vườn rau xanh','Căn phòng kỳ thú','Bữa tiệc của làng']),
 3: ('Vương quốc Kỳ Thú', 'Thu thập những chiếc chìa khóa để mở cánh cổng của vương quốc.', 'Hiệp sĩ ngôn từ', ['Học viện Happy','Hội sở thích','Tháp thời tiết','Mê cung vị trí','Cỗ máy ngày tháng','Phố nghề nghiệp','Lịch thần kỳ','Vườn bốn mùa','Cầu số bí ẩn','Rừng côn trùng']),
 4: ('Thành phố Khám Phá', 'Đi qua các khu phố và giúp mọi người bằng tiếng Anh.', 'Hướng dẫn viên tài ba', ['Buổi sáng năng lượng','Trường học sáng tạo','Quảng trường lớn','Bến xe kỳ diệu','Vườn cảm xúc','Sân vận động','Mê cung đường phố','Chợ sắc màu','Tháp đồng hồ','Lễ hội ánh sáng']),
 5: ('Hành tinh Tương Lai', 'Chu du qua các vùng đất và góp phần bảo vệ hành tinh xanh.', 'Đại sứ hành tinh', ['Trạm sức khỏe','Sân bay phiêu lưu','Rừng xanh','Trạm cứu Trái Đất','Phòng kế hoạch','Phòng công nghệ','Hội những người bạn','Cỗ máy thời gian','Bếp sáng tạo','Ngày hội thế giới']),
}

class Journey:
    def __init__(self, lessons, progress, finals):
        self.lessons, self.progress, self.finals = lessons, progress, finals
    def best(self, key, mode):
        return self.progress.data.get(f'{key}:{mode}', {}).get('best', 0)
    def passed(self, key):
        return self.best(key,'cards') > 0 and max(self.best(key,'quiz'),self.best(key,'listen')) >= 2
    def unlocked(self, key):
        grade, stage = map(int, key.split('-'))
        return all(self.passed(f'{grade}-{n}') for n in range(1,stage))
    def count(self, grade):
        return sum(self.passed(f'{grade}-{n}') for n in range(1,11))
    def next_key(self, grade):
        return next((f'{grade}-{n}' for n in range(1,11) if not self.passed(f'{grade}-{n}')), None)
    def final_ready(self, grade):
        return self.count(grade) == 10
    def final_best(self, grade):
        return self.finals.data.get(f'{grade}-final:review',{}).get('best',0)
    def badges(self, grade):
        n=self.count(grade)
        return [n>=3,n>=6,n>=10,self.final_ready(grade) and self.final_best(grade)>=2]
    def review_questions(self, grade, rng=None):
        rng = rng or random.Random()
        questions=[]
        for n in range(1,11):
            key=f'{grade}-{n}'
            # Mỗi chủ đề góp một câu. Trộn dạng nghe và chọn nghĩa.
            mode='listen' if n%2==0 else 'quiz'
            q=rng.choice(make_questions(self.lessons[key],mode,rng)).copy()
            q.update(key=key,mode=mode)
            questions.append(q)
        rng.shuffle(questions)
        return questions
