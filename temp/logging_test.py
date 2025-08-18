import logging, os

current_file_name = os.path.basename(__file__)
# 配置日志格式和日期格式
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s: %(message)s',
    datefmt='%Y/%m/%d %H:%M:%S',
    filename=f"{current_file_name}.log",  # 指定日志文件路径
)

# 测试日志输出
logging.debug('这是一个调试信息')
logging.info('这是一个信息')
logging.warning('这是一个警告')
logging.error('这是一个错误')
logging.critical('这是一个严重错误')

def func1():
    logging.info('This is from func1')


def func2():
    logging.debug('This is from func2')


if __name__ == '__main__':
    func1()
    func2()
