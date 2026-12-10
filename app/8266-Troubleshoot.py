import esp
import network

esp.check_fw()
print("flash size: ")
print(esp.flash_size())
