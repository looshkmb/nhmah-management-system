# utils.py

def calculate_points(weight):
    """
    يحسب عدد النقاط حسب الوزن.
    كل 10 طن = نقطة واحدة (مثال قابل للتعديل)
    """
    return max(1, int(weight / 40))
