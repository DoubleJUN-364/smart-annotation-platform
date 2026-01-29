import os
path="hello smart annotation platform"
# 打印
print(path,'\n'*2)
# 获取文件路径
path1=r"E:\Delta Force\WeGameLauncher"
# 统计文件夹内的文件，以文件名统计
a=os.listdir(path1)
# 打印文件中第一个文件
print(a[1])
# 用列表推导式，先遍历，再添加条件，用join函数加入路径并将其拼接成完整路径去查找判定文件，条件达成的文件放入files中。
files = [item for item in a if os.path.isfile(os.path.join(path1, item))]
# 统计文件的长度
b=len(files)
# 打印文件数量
print(f'文件数共有{b}个')
print(files)
exe=0
dll=0
for i in a :
    if i.endswith('.exe'):
        exe+=1
        print('exe文件+1')
    elif i.endswith('.dll'):
        dll+=1
        print('dll文件+1')
print(f'exe文件共有：{exe}个')
print(f'dll文件共有：{dll}个')

