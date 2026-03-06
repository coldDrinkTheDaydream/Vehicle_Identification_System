import torch
print("PyTorch版本：", torch.__version__)
print("是否支持CUDA：", torch.cuda.is_available())  # 输出True则表示成功