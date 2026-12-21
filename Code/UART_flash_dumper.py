#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 19:20:38 2026
"""

import serial
import time


def get_spi_flash(start_address, data_length):
    """
    Connects to /dev/ttyUSB0 and sends a command to the OS to extract data.

    Parameters
    ----------
    start_address : str
        A hex string which desctibes the adress to start reading from.
    data_length : int
        A base 10 number which is exactly the number of bits to read. 
        This must be a multiple of 16 for a good read.

    Returns
    -------
    Firmware Dump
        String of hex characters from the device.
    """    
    print('READ PARAMETERS:')
    print(f'\t FROM: {start_address}')
    print(f'\t TO: {hex(int(start_address, 16) + data_length)}')
    print(f'\t ETA: {0.0005*data_length} seconds')
    print('READING...')
    ser = serial.Serial(port='/dev/ttyUSB0', baudrate=57600, 
                        timeout=0.0005*data_length) 
    #This timeout was found to be a good length through experimentation.
    command =  f'spi rd {start_address} {data_length}\r\n'.encode('utf-8')
    ser.write(command)
    time.sleep(0.1)
    ser.readline()
    response = ser.read(data_length*3)
    ser.close()
    return response.decode('utf-8').strip()[:-8]


max_read_length = 1000000 
#From experimentation this is the biggest round number the OS could extract 
#without a malloc error, a ram limitation. The following loop then makes up for
#that to get the whole 16Mb
results_list = []
for i in range(16):
    time.sleep(1)
    print()
    this_read = get_spi_flash(hex(i*max_read_length), max_read_length)
    results_list.append(this_read)


print()
print("FINISHED DUMPS, COMBINING...")
memory_string = ""
for i in results_list:
    memory_string += i


print()
print("FINISHED COMBINING, WRITING OUT...")
open('python_dumped.txt', 'w').write(memory_string)
#The final result is a wrong-endian set of strings of hex chars 
#written to a text file.