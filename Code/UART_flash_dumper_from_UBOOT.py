#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 19:20:38 2026
"""

import serial
import time


def get_spi_flash(start_address, data_length):
    """
    Connects to /dev/ttyUSB0 and sends a command to UART to extract data.

    Parameters
    ----------
    start_address : str
        A hex string which desctibes the adress to start reading from.
    data_length : str
        A hex string describing the lenght of you want to read. 
        Must be a multiple of 16.

    Returns
    -------
    Firmware Dump
        String of hex characters from the device.
    """
    print('READ PARAMETERS:')
    print(f'\t FROM: {start_address}')
    print(f'\t TO: {hex(int(start_address, 16) + int(data_length, 16))}')
    print(f'\t ETA: {0.001*int(data_length, 16)} seconds')
    print('READING...')
    ser = serial.Serial(port='/dev/ttyUSB0', baudrate=57600, 
                        timeout=0.001*int(data_length, 16))
    #This timeout was found to be a good length through experimentation.
    command =  f'spi read {start_address} {data_length}\r\n'.encode('utf-8')
    ser.write(command)
    time.sleep(0.1)
    ser.readline()
    response = ser.read(int(data_length, 16)*100)
    ser.close()
    
    output = response.decode('utf-8').strip().split("\r")[1][:-2]
    #The above formats the god awful string that UBOOT passes back
    return output

def output_string_format(raw_in_string):
    """
    Makes sure every individual byte is in a strict two hex char format. 
    I.e. it makes sure the number 11 apears as 0b rather than b.

    Parameters
    ----------
    raw_in_string : str
        The input string to clean up with some bytes inputed as single chars.

    Returns
    -------
    Formatted String
        Two hex char formatted list of bytes.
    """
    in_string_list = raw_in_string.split()
    byteified = ""
    for i in in_string_list:
        if len(i) == 2:
            byteified += i
        elif len(i) == 1:
            byteified += "0" + i
    
    out = byteified
    
    return out
    
max_read_length = 0x186a0
#From experimentation this is the biggest round number the OS could extract 
#without a malloc error, a ram limitation. The following loop then makes up for
#that to get the whole 16Mb
results_list = []
for i in range(160):
    time.sleep(2)
    print()
    this_read = get_spi_flash(hex(i*max_read_length), hex(max_read_length))
    results_list.append(this_read)

print()
print("FINISHED DUMPS, COMBINING...")
memory_string = ""
for i in results_list:
    memory_string += output_string_format(i)

print()
print("FINISHED COMBINING, WRITING OUT...")
open('python_UBOOT_dumped.txt', 'w').write(memory_string)
#The final result is a wrong-endian set of strings of hex chars 
#written to a text file.