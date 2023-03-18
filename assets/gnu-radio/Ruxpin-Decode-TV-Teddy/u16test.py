#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Not titled yet
# GNU Radio version: 3.10.3.0

from packaging.version import Version as StrictVersion

if __name__ == '__main__':
    import ctypes
    import sys
    if sys.platform.startswith('linux'):
        try:
            x11 = ctypes.cdll.LoadLibrary('libX11.so')
            x11.XInitThreads()
        except:
            print("Warning: failed to XInitThreads()")

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio.filter import firdes
import sip
from gnuradio import analog
from gnuradio import audio
from gnuradio import blocks
import pmt
from gnuradio import filter
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import video_sdl
from gnuradio.qtgui import Range, RangeWidget
from PyQt5 import QtCore



from gnuradio import qtgui

class u16test(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Not titled yet", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Not titled yet")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except:
            pass
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "u16test")

        try:
            if StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
                self.restoreGeometry(self.settings.value("geometry").toByteArray())
            else:
                self.restoreGeometry(self.settings.value("geometry"))
        except:
            pass

        ##################################################
        # Variables
        ##################################################
        self.num_snd_samples = num_snd_samples = 16
        self.variable_qtgui_range_0 = variable_qtgui_range_0 = num_snd_samples
        self.sound_lines_2 = sound_lines_2 = 233
        self.sound_lines_1 = sound_lines_1 = 234
        self.samp_rate = samp_rate = 14318182
        self.fin_decimation = fin_decimation = 21
        self.field_2_start = field_2_start = 23
        self.field_1_start = field_1_start = 23
        self.aud_samp_pad = aud_samp_pad = 142

        ##################################################
        # Blocks
        ##################################################
        self._variable_qtgui_range_0_range = Range(0, 100, 1, num_snd_samples, 200)
        self._variable_qtgui_range_0_win = RangeWidget(self._variable_qtgui_range_0_range, self.set_variable_qtgui_range_0, "'variable_qtgui_range_0'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._variable_qtgui_range_0_win)
        self.video_sdl_sink_0 = video_sdl.sink_s(0, 910, 526, (910*2), (526*2))
        self.rational_resampler_xxx_0 = filter.rational_resampler_fff(
                interpolation=1,
                decimation=fin_decimation,
                taps=[],
                fractional_bw=0)
        self.qtgui_time_sink_x_2 = qtgui.time_sink_f(
            1024, #size
            round((samp_rate / (478660 / ((sound_lines_1 + sound_lines_2) * num_snd_samples)))/fin_decimation), #samp_rate
            'after filter', #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_x_2.set_update_time(0.10)
        self.qtgui_time_sink_x_2.set_y_axis(-1, 1)

        self.qtgui_time_sink_x_2.set_y_label('Amplitude', "")

        self.qtgui_time_sink_x_2.enable_tags(True)
        self.qtgui_time_sink_x_2.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_x_2.enable_autoscale(False)
        self.qtgui_time_sink_x_2.enable_grid(True)
        self.qtgui_time_sink_x_2.enable_axis_labels(True)
        self.qtgui_time_sink_x_2.enable_control_panel(False)
        self.qtgui_time_sink_x_2.enable_stem_plot(False)


        labels = ['Signal 1', 'Signal 2', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_time_sink_x_2.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_time_sink_x_2.set_line_label(i, labels[i])
            self.qtgui_time_sink_x_2.set_line_width(i, widths[i])
            self.qtgui_time_sink_x_2.set_line_color(i, colors[i])
            self.qtgui_time_sink_x_2.set_line_style(i, styles[i])
            self.qtgui_time_sink_x_2.set_line_marker(i, markers[i])
            self.qtgui_time_sink_x_2.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_x_2_win = sip.wrapinstance(self.qtgui_time_sink_x_2.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_time_sink_x_2_win)
        self.qtgui_freq_sink_x_0 = qtgui.freq_sink_f(
            1024, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "", #name
            1,
            None # parent
        )
        self.qtgui_freq_sink_x_0.set_update_time(0.10)
        self.qtgui_freq_sink_x_0.set_y_axis((-1), 6555)
        self.qtgui_freq_sink_x_0.set_y_label('Relative Gain', 'dB')
        self.qtgui_freq_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.qtgui_freq_sink_x_0.enable_autoscale(False)
        self.qtgui_freq_sink_x_0.enable_grid(False)
        self.qtgui_freq_sink_x_0.set_fft_average(1.0)
        self.qtgui_freq_sink_x_0.enable_axis_labels(True)
        self.qtgui_freq_sink_x_0.enable_control_panel(False)
        self.qtgui_freq_sink_x_0.set_fft_window_normalized(False)


        self.qtgui_freq_sink_x_0.set_plot_pos_half(not True)

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_freq_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_freq_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_freq_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_freq_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_freq_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_freq_sink_x_0_win = sip.wrapinstance(self.qtgui_freq_sink_x_0.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_freq_sink_x_0_win)
        self.low_pass_filter_0 = filter.fir_filter_fff(
            1,
            firdes.low_pass(
                1,
                (samp_rate / (478660 / ((sound_lines_1 + sound_lines_2) * num_snd_samples))),
                4000,
                1000,
                window.WIN_HAMMING,
                6.76))
        self.high_pass_filter_0 = filter.interp_fir_filter_fff(
            1,
            firdes.high_pass(
                1,
                ((samp_rate / (478660 / ((sound_lines_1 + sound_lines_2) * num_snd_samples)))/fin_decimation),
                200,
                30,
                window.WIN_HAMMING,
                6.76))
        self.blocks_vector_to_stream_1_0_0 = blocks.vector_to_stream(gr.sizeof_short*1, 910)
        self.blocks_vector_to_stream_1_0 = blocks.vector_to_stream(gr.sizeof_short*1, 910)
        self.blocks_vector_to_stream_0_1_0 = blocks.vector_to_stream(gr.sizeof_short*910, 263)
        self.blocks_vector_to_stream_0_1 = blocks.vector_to_stream(gr.sizeof_short*910, 263)
        self.blocks_uchar_to_float_0 = blocks.uchar_to_float()
        self.blocks_throttle_0 = blocks.throttle(gr.sizeof_char*1, (samp_rate*2),True)
        self.blocks_stream_to_vector_0_0 = blocks.stream_to_vector(gr.sizeof_short*1, ((263*910)))
        self.blocks_stream_to_streams_0 = blocks.stream_to_streams(gr.sizeof_short*((263*910)), 2)
        self.blocks_stream_mux_0 = blocks.stream_mux(gr.sizeof_short*1, (sound_lines_1*num_snd_samples,sound_lines_2*num_snd_samples))
        self.blocks_stream_demux_0_1 = blocks.stream_demux(gr.sizeof_short*910, (field_2_start,sound_lines_2,263-(field_2_start+sound_lines_2)))
        self.blocks_stream_demux_0_0_0 = blocks.stream_demux(gr.sizeof_short*1, (aud_samp_pad, num_snd_samples, 910-(aud_samp_pad+num_snd_samples)))
        self.blocks_stream_demux_0_0 = blocks.stream_demux(gr.sizeof_short*1, (aud_samp_pad, num_snd_samples, 910-(aud_samp_pad+num_snd_samples)))
        self.blocks_stream_demux_0 = blocks.stream_demux(gr.sizeof_short*910, (field_1_start,sound_lines_1,263-(field_1_start+sound_lines_1)))
        self.blocks_short_to_float_1 = blocks.short_to_float(1, 255)
        self.blocks_null_sink_2 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_1_1 = blocks.null_sink(gr.sizeof_short*1)
        self.blocks_null_sink_1_0_0 = blocks.null_sink(gr.sizeof_short*1)
        self.blocks_null_sink_1_0 = blocks.null_sink(gr.sizeof_short*1)
        self.blocks_null_sink_1 = blocks.null_sink(gr.sizeof_short*1)
        self.blocks_null_sink_0_1 = blocks.null_sink(gr.sizeof_short*910)
        self.blocks_null_sink_0_0_0 = blocks.null_sink(gr.sizeof_short*910)
        self.blocks_null_sink_0_0 = blocks.null_sink(gr.sizeof_short*910)
        self.blocks_null_sink_0 = blocks.null_sink(gr.sizeof_short*910)
        self.blocks_multiply_const_vxx_2 = blocks.multiply_const_ff(.5)
        self.blocks_multiply_const_vxx_1 = blocks.multiply_const_ff(2)
        self.blocks_multiply_const_vxx_0 = blocks.multiply_const_ff(256)
        self.blocks_float_to_short_0 = blocks.float_to_short(1, 255)
        self.blocks_file_source_0_0 = blocks.file_source(gr.sizeof_char*1, 'vhsdecode-source.tbc', False, 0, 0)
        self.blocks_file_source_0_0.set_begin_tag(pmt.PMT_NIL)
        self.blocks_divide_xx_0 = blocks.divide_ff(1)
        self.blocks_delay_0 = blocks.delay(gr.sizeof_float*1, variable_qtgui_range_0)
        self.blocks_deinterleave_0 = blocks.deinterleave(gr.sizeof_float*1, 1)
        self.blocks_add_xx_1 = blocks.add_vff(1)
        self.blocks_add_xx_0 = blocks.add_vff(1)
        self.blocks_add_const_vxx_1 = blocks.add_const_ff((-.45))
        self.audio_sink_0 = audio.sink((round((samp_rate / (478660 / ((sound_lines_1 + sound_lines_2) * num_snd_samples)))/fin_decimation)), '', True)
        self.analog_rail_ff_1 = analog.rail_ff(0, 1)
        self.analog_const_source_x_0 = analog.sig_source_f(0, analog.GR_CONST_WAVE, 0, 0, 65536)


        ##################################################
        # Connections
        ##################################################
        self.connect((self.analog_const_source_x_0, 0), (self.blocks_divide_xx_0, 1))
        self.connect((self.analog_rail_ff_1, 0), (self.blocks_float_to_short_0, 0))
        self.connect((self.analog_rail_ff_1, 0), (self.qtgui_freq_sink_x_0, 0))
        self.connect((self.blocks_add_const_vxx_1, 0), (self.blocks_multiply_const_vxx_1, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.blocks_divide_xx_0, 0))
        self.connect((self.blocks_add_xx_1, 0), (self.blocks_multiply_const_vxx_2, 0))
        self.connect((self.blocks_deinterleave_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.blocks_deinterleave_0, 1), (self.blocks_multiply_const_vxx_0, 0))
        self.connect((self.blocks_delay_0, 0), (self.blocks_add_xx_1, 0))
        self.connect((self.blocks_divide_xx_0, 0), (self.analog_rail_ff_1, 0))
        self.connect((self.blocks_file_source_0_0, 0), (self.blocks_throttle_0, 0))
        self.connect((self.blocks_float_to_short_0, 0), (self.blocks_stream_to_vector_0_0, 0))
        self.connect((self.blocks_float_to_short_0, 0), (self.video_sdl_sink_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.blocks_multiply_const_vxx_1, 0), (self.low_pass_filter_0, 0))
        self.connect((self.blocks_multiply_const_vxx_2, 0), (self.blocks_add_const_vxx_1, 0))
        self.connect((self.blocks_short_to_float_1, 0), (self.blocks_add_xx_1, 1))
        self.connect((self.blocks_short_to_float_1, 0), (self.blocks_delay_0, 0))
        self.connect((self.blocks_stream_demux_0, 0), (self.blocks_null_sink_0, 0))
        self.connect((self.blocks_stream_demux_0, 2), (self.blocks_null_sink_0_0, 0))
        self.connect((self.blocks_stream_demux_0, 1), (self.blocks_vector_to_stream_1_0, 0))
        self.connect((self.blocks_stream_demux_0_0, 0), (self.blocks_null_sink_1, 0))
        self.connect((self.blocks_stream_demux_0_0, 2), (self.blocks_null_sink_1_0, 0))
        self.connect((self.blocks_stream_demux_0_0, 1), (self.blocks_stream_mux_0, 0))
        self.connect((self.blocks_stream_demux_0_0_0, 2), (self.blocks_null_sink_1_0_0, 0))
        self.connect((self.blocks_stream_demux_0_0_0, 0), (self.blocks_null_sink_1_1, 0))
        self.connect((self.blocks_stream_demux_0_0_0, 1), (self.blocks_stream_mux_0, 1))
        self.connect((self.blocks_stream_demux_0_1, 2), (self.blocks_null_sink_0_0_0, 0))
        self.connect((self.blocks_stream_demux_0_1, 0), (self.blocks_null_sink_0_1, 0))
        self.connect((self.blocks_stream_demux_0_1, 1), (self.blocks_vector_to_stream_1_0_0, 0))
        self.connect((self.blocks_stream_mux_0, 0), (self.blocks_short_to_float_1, 0))
        self.connect((self.blocks_stream_to_streams_0, 0), (self.blocks_vector_to_stream_0_1, 0))
        self.connect((self.blocks_stream_to_streams_0, 1), (self.blocks_vector_to_stream_0_1_0, 0))
        self.connect((self.blocks_stream_to_vector_0_0, 0), (self.blocks_stream_to_streams_0, 0))
        self.connect((self.blocks_throttle_0, 0), (self.blocks_uchar_to_float_0, 0))
        self.connect((self.blocks_uchar_to_float_0, 0), (self.blocks_deinterleave_0, 0))
        self.connect((self.blocks_vector_to_stream_0_1, 0), (self.blocks_stream_demux_0, 0))
        self.connect((self.blocks_vector_to_stream_0_1_0, 0), (self.blocks_stream_demux_0_1, 0))
        self.connect((self.blocks_vector_to_stream_1_0, 0), (self.blocks_stream_demux_0_0, 0))
        self.connect((self.blocks_vector_to_stream_1_0_0, 0), (self.blocks_stream_demux_0_0_0, 0))
        self.connect((self.high_pass_filter_0, 0), (self.audio_sink_0, 0))
        self.connect((self.high_pass_filter_0, 0), (self.blocks_null_sink_2, 0))
        self.connect((self.high_pass_filter_0, 0), (self.qtgui_time_sink_x_2, 0))
        self.connect((self.low_pass_filter_0, 0), (self.rational_resampler_xxx_0, 0))
        self.connect((self.rational_resampler_xxx_0, 0), (self.high_pass_filter_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "u16test")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_num_snd_samples(self):
        return self.num_snd_samples

    def set_num_snd_samples(self, num_snd_samples):
        self.num_snd_samples = num_snd_samples
        self.set_variable_qtgui_range_0(self.num_snd_samples)
        self.high_pass_filter_0.set_taps(firdes.high_pass(1, ((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation), 200, 30, window.WIN_HAMMING, 6.76))
        self.low_pass_filter_0.set_taps(firdes.low_pass(1, (self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples))), 4000, 1000, window.WIN_HAMMING, 6.76))
        self.qtgui_time_sink_x_2.set_samp_rate(round((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation))

    def get_variable_qtgui_range_0(self):
        return self.variable_qtgui_range_0

    def set_variable_qtgui_range_0(self, variable_qtgui_range_0):
        self.variable_qtgui_range_0 = variable_qtgui_range_0
        self.blocks_delay_0.set_dly(self.variable_qtgui_range_0)

    def get_sound_lines_2(self):
        return self.sound_lines_2

    def set_sound_lines_2(self, sound_lines_2):
        self.sound_lines_2 = sound_lines_2
        self.high_pass_filter_0.set_taps(firdes.high_pass(1, ((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation), 200, 30, window.WIN_HAMMING, 6.76))
        self.low_pass_filter_0.set_taps(firdes.low_pass(1, (self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples))), 4000, 1000, window.WIN_HAMMING, 6.76))
        self.qtgui_time_sink_x_2.set_samp_rate(round((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation))

    def get_sound_lines_1(self):
        return self.sound_lines_1

    def set_sound_lines_1(self, sound_lines_1):
        self.sound_lines_1 = sound_lines_1
        self.high_pass_filter_0.set_taps(firdes.high_pass(1, ((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation), 200, 30, window.WIN_HAMMING, 6.76))
        self.low_pass_filter_0.set_taps(firdes.low_pass(1, (self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples))), 4000, 1000, window.WIN_HAMMING, 6.76))
        self.qtgui_time_sink_x_2.set_samp_rate(round((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation))

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.blocks_throttle_0.set_sample_rate((self.samp_rate*2))
        self.high_pass_filter_0.set_taps(firdes.high_pass(1, ((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation), 200, 30, window.WIN_HAMMING, 6.76))
        self.low_pass_filter_0.set_taps(firdes.low_pass(1, (self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples))), 4000, 1000, window.WIN_HAMMING, 6.76))
        self.qtgui_freq_sink_x_0.set_frequency_range(0, self.samp_rate)
        self.qtgui_time_sink_x_2.set_samp_rate(round((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation))

    def get_fin_decimation(self):
        return self.fin_decimation

    def set_fin_decimation(self, fin_decimation):
        self.fin_decimation = fin_decimation
        self.high_pass_filter_0.set_taps(firdes.high_pass(1, ((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation), 200, 30, window.WIN_HAMMING, 6.76))
        self.qtgui_time_sink_x_2.set_samp_rate(round((self.samp_rate / (478660 / ((self.sound_lines_1 + self.sound_lines_2) * self.num_snd_samples)))/self.fin_decimation))

    def get_field_2_start(self):
        return self.field_2_start

    def set_field_2_start(self, field_2_start):
        self.field_2_start = field_2_start

    def get_field_1_start(self):
        return self.field_1_start

    def set_field_1_start(self, field_1_start):
        self.field_1_start = field_1_start

    def get_aud_samp_pad(self):
        return self.aud_samp_pad

    def set_aud_samp_pad(self, aud_samp_pad):
        self.aud_samp_pad = aud_samp_pad




def main(top_block_cls=u16test, options=None):

    if StrictVersion("4.5.0") <= StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
        style = gr.prefs().get_string('qtgui', 'style', 'raster')
        Qt.QApplication.setGraphicsSystem(style)
    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
