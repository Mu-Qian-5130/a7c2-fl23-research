"""Exercise packaged imports, assets and offline contracts, without USB."""
import importlib
from pathlib import Path
import tempfile


def check_dcp_conversion(selected):
    """Exercise actual DCP/CUBE conversion, including native-only defaults."""
    import copy,json
    import numpy as np
    from looktool import compilelook,lookfile,rawidentity,iconfile,dcpexport,rawprofiles
    from desktopapp.paths import ROOT
    names=[]
    with tempfile.TemporaryDirectory(prefix='a7c2-dcp-smoke-') as temporary:
        folder=Path(temporary)
        sources=[ROOT/'src/looks/assets/cube-dcp-base.dcp']
        for row in selected:
            if row['document'].get('raw_profile') is not None:
                source=folder/('slot%d.dcp'%row['slot'])
                source.write_bytes(rawidentity.source_bytes(row['document']['raw_profile']))
                sources.append(source)
        for source in sources:
            target,report,info=compilelook.dcp_targets(np.array([[.1,.2,.3],[.8,.6,.4],[.3,.3,.3]]),source)
            assert target.shape==(3,3) and np.isfinite(target).all()
            assert not report['Lightroom_reference_used'] and not report['full_adobe_renderer']
            names.append(info['profile'])
        document=selected[3]['document']
        for title,icon in [('plain',None),('four-character',iconfile.from_text('F400'))]:
            value=copy.deepcopy(document);value.pop('menu_icon',None)
            if icon:value['menu_icon']=icon
            path=folder/(title+'.a7look');path.write_text(json.dumps(value),encoding='utf-8')
            actual=lookfile.read(path)
            assert actual==value and len(lookfile.writer_document(actual))==1215
        cube=folder/'identity.cube'
        cube.write_text('LUT_3D_SIZE 2\n0 0 0\n1 0 0\n0 1 0\n1 1 0\n0 0 1\n1 0 1\n0 1 1\n1 1 1\n',encoding='ascii')
        output=folder/'probe.dcp'
        dcpexport.cube_profile(cube,'Packaged DCP Probe',output,dimensions=(12,16,16))
        assert rawprofiles.dcp_info(output)['profile']=='Packaged DCP Probe'
    return dict(profiles_evaluated=names,structural_export_roundtrip=True,
                cube_to_dcp='passed',real_optimizer_run=False,camera_io=False)


def check_audio_preview(path):
    """Load the packaged preview backend without playing on the user's speakers."""
    from PySide6.QtCore import QCoreApplication,QEventLoop,QTimer,QUrl
    from PySide6.QtMultimedia import QAudioOutput,QMediaPlayer
    app=QCoreApplication.instance() or QCoreApplication([])
    player=QMediaPlayer();loop=QEventLoop()
    player.mediaStatusChanged.connect(lambda status:loop.quit() if status in (
        QMediaPlayer.MediaStatus.LoadedMedia,QMediaPlayer.MediaStatus.InvalidMedia) else None)
    player.errorOccurred.connect(lambda *args:loop.quit())
    QTimer.singleShot(5000,loop.quit)
    player.setSource(QUrl.fromLocalFile(str(path)))
    loop.exec()
    assert player.error()==QMediaPlayer.Error.NoError,player.errorString()
    assert player.mediaStatus()==QMediaPlayer.MediaStatus.LoadedMedia and player.duration()>0
    player.setSource(QUrl())
    return dict(backend_load='passed',speaker_playback=False)


def check_audio_conversion():
    """Convert generated mono/stereo/compressed audio using shipped dependencies.

    Importing sound_cli alone does not exercise its lazy media/codec imports.
    Keep this in the frozen self-test so omitted stdlib modules (such as wave)
    and a missing ffmpeg executable fail before a desktop build is distributed.
    """
    import math
    import struct
    import subprocess
    import wave
    import imageio_ffmpeg
    import media
    import native_codec
    import sound_cli
    import json

    executable = Path(imageio_ffmpeg.get_ffmpeg_exe()).resolve(strict=True)
    assert executable.is_file()
    results = {}
    with tempfile.TemporaryDirectory(prefix='a7c2-audio-smoke-') as temporary:
        root = Path(temporary)
        rate = 44100
        samples = [round(8000 * math.sin(2 * math.pi * 660 * i / rate))
                   for i in range(round(rate * .12))]
        mono = root / 'generated mono.wav'
        native_codec.write_wav(mono, samples, rate)
        stereo = root / 'generated stereo.wav'
        with wave.open(str(stereo), 'wb') as output:
            output.setparams((2, 2, rate, 0, 'NONE', 'not compressed'))
            output.writeframes(b''.join(struct.pack('<hh', x, round(x / 2)) for x in samples))
        compressed = root / 'generated stereo.mp3'
        encoded = subprocess.run([str(executable), '-nostdin', '-v', 'error', '-n',
            '-i', str(stereo), '-c:a', 'libmp3lame', str(compressed)],
            capture_output=True, timeout=60)
        assert encoded.returncode == 0, encoded.stderr.decode('utf-8', errors='replace')
        for label, source in (('mono_wav', mono), ('stereo_wav', stereo), ('stereo_mp3', compressed)):
            original = source.read_bytes()
            output = root / label
            report = media.convert(source, output, duration=.08, peak=.4,
                                   ffmpeg=str(executable))
            payload = (output / 'custom-native.private.bin').read_bytes()
            preview, preview_rate = native_codec.read_wav(output / 'preview.private.wav')
            assert 0 < len(payload) <= 51200 and len(payload) % 64 == 0
            assert len(payload) == report['encoded_bytes']
            assert preview_rate == 24000 and len(preview) == 1920 and any(preview)
            assert preview == native_codec.decode(payload)[:len(preview)]
            assert source.read_bytes() == original and report['camera_io'] is False
            results[label] = 'passed'
        workspace=root/'pending-camera-task';workspace.mkdir()
        state=dict(schema=sound_cli.SCHEMA,pending=dict(command='on',outcome='needs_review',job='synthetic-native-job'))
        sound_cli.save(workspace,state)
        original_state=(workspace/'sound.private.json').read_bytes()
        converted=sound_cli.import_audio(workspace,state,mono,duration=.08,peak=.4)
        assert converted['camera_io'] is False and converted['phase']=='converted_offline'
        assert (workspace/'sound.private.json').read_bytes()==original_state
        assert (workspace/'conversion.private.json').is_file()
        results['unresolved_camera_task_does_not_block_conversion']='passed'
        initial=Path(sound_cli.selected_conversion(workspace,None))
        results['computer_preview']=check_audio_preview(initial/'preview.private.wav')
        original_payload=(initial/'custom-native.private.bin').read_bytes()
        louder=sound_cli.volume_audio(workspace,decibels=3)
        assert louder['volume_gain_db']==3 and louder['camera_io'] is False
        adjusted=Path(sound_cli.selected_conversion(workspace,None))
        adjusted_preview,_=native_codec.read_wav(adjusted/'preview.private.wav')
        assert adjusted_preview==native_codec.decode((adjusted/'custom-native.private.bin').read_bytes())[:len(adjusted_preview)]
        sound_cli.volume_audio(workspace,reset=True)
        assert (Path(sound_cli.selected_conversion(workspace,None))/'custom-native.private.bin').read_bytes()==original_payload
        assert (workspace/'sound.private.json').read_bytes()==original_state
        results['offline_volume_and_exact_reset']='passed'
        import trial
        failed=workspace/'failed-enable';failed.mkdir()
        events=[dict(event=event,stage='shutter.staged.so',mode=0) for event in (
            'native_stage_intent','native_intent','native_result_verified','native_cleanup_verified')]
        evidence=dict(schema='a7c2-shutter-job/1',phase='needs_review',
            camera_firmware_written=False,journal=events)
        trial.save(failed,evidence)
        before=(failed/'job.private.json').read_bytes()
        state.update(history=[],native_job=str(failed),pending=dict(command='on',job=str(failed)))
        assert sound_cli.retire_readonly_failure(workspace,state)
        assert state['pending'] is None and state['native_job'] is None
        assert (failed/'job.private.json').read_bytes()==before
        evidence['journal']=[dict(e,mode=1) for e in events]
        assert not trial.completed_readonly_failure(evidence)
        results['completed_readonly_failure_released_unknown_write_still_blocked']='passed'
        import buffer_trial
        old=root/'completed-audio';old.mkdir()
        raw=bytearray(208)
        struct.pack_into('<8sIIq',raw,0,b'A7PCM001',1,10,0)
        struct.pack_into('<6I',raw,88,0,0xffffffff,1,1,1,0)
        struct.pack_into('<8I',raw,112,0,0,0,0,1,3776,1,0)
        struct.pack_into('<4I',raw,192,0,0,0xffffffff,1)
        prior=dict(identity={'model':'ILCE-7CM2','serial_sha256':'offline-only'},
                   result=buffer_trial.parse(raw),lease_token_hex=bytes(range(16)).hex())
        trial.save(old,prior);(old/'report.private.bin').write_bytes(raw)
        class MarkerCamera:
            identity=prior['identity']
            marker=buffer_trial.initial_marker(prior)
            def read(self,*args):return self.marker
            def temp_read(self,*args):return None
            def temp_remove(self,name):
                assert name=='shutter.custom.lease'
                self.marker=None
        marker_camera=MarkerCamera()
        replacement=buffer_trial.replace_completed_marker(marker_camera,root,[old])
        assert replacement['completed_prior_marker_replaced'] and marker_camera.marker is None
        assert replacement['previous_cp_handle_released'] is False
        results['completed_sound_marker_replaced_before_next_registration']='passed'
    return dict(results, preview_rate_hz=24000, camera_io=False,
                bundled_ffmpeg='passed')


def check_look_identity(selected):
    import copy,json
    from desktopapp.cameraapi import look_payload
    from looktool import lookfile
    cases=0
    with tempfile.TemporaryDirectory(prefix='a7c2-look-id-') as temporary:
        folder=Path(temporary)
        for row in selected:
            doc=copy.deepcopy(row['document']);doc.pop('menu_icon',None);doc.pop('id',None)
            base=look_payload(doc)
            path=folder/('slot%d.a7look'%row['slot'])
            path.write_text(json.dumps(doc),encoding='utf-8')
            assert 'id' not in lookfile.read(path)
            for source,expected in [(' n ',b'N\0\0\0'),(' nc ',b'NC\0\0'),(' k400 ',b'K400')]:
                doc['id']=source;path.write_text(json.dumps(doc),encoding='utf-8')
                parsed=lookfile.read(path)
                assert parsed['schema']==lookfile.FULL_SCHEMA
                assert parsed['id']==expected.rstrip(b'\0').decode('ascii')
                assert look_payload(parsed)==base+expected
                cases+=1
    return dict(wire_cases=cases,old_v2_without_id='passed',camera_io=False)


def run():
    # This guard precedes all application imports and remains active for the run.
    import usb.core
    def no_device(*args,**kwargs):
        raise AssertionError('Packaged offline self-test must never enumerate physical USB')
    usb.core.find=no_device
    from desktopapp.worker import setup_runtime
    setup_runtime()
    import json,sys
    from desktopapp.paths import ROOT
    sys.path[:0]=[str(ROOT/'src/shutter_sound')]
    from PySide6.QtWidgets import QApplication
    app=QApplication.instance() or QApplication([])
    from desktopapp import presets
    from desktopapp.profilelibrary import location
    from looktool import lookfile
    library=location()
    collection=json.loads((library/'catalog.json').read_text(encoding='utf-8'))
    profiles=collection['profiles']
    assert profiles and all((library/row['a7look']).is_file() for row in profiles)
    if collection['schema']=='a7c2-profile-library/2':
        assert all((library/row['dcp']).is_file() for row in profiles)
    else:assert collection['schema']=='a7c2-install-looks/1' and collection['count']==len(profiles)==6
    selected=[dict(row,document=lookfile.read(row['path'])) for row in presets.catalog()]
    assert [row['document']['name'] for row in selected]==list(presets.NAMES)
    for row in selected:lookfile.writer_document(row['document'])
    look_identity=check_look_identity(selected)
    from desktopapp.lookeditor import LookEditor
    editor=LookEditor();editor.set_slots(list(range(1,19)))
    row=editor.add_row(18);row.action.setCurrentIndex(1);row.set_file(selected[0]['path'])
    assert editor.values()[0]['slot']==18 and not editor.errors()
    editor.set_slots(list(range(1,7)))
    assert editor.values()[0]['slot']==18 and editor.errors()
    editor.close()
    import paramiko
    from Cryptodome.PublicKey import ECC
    raw=ECC.generate(curve='Ed25519').public_key().export_key(format='raw')
    blob=b'\0\0\0\x0bssh-ed25519\0\0\0\x20'+raw
    assert paramiko.Ed25519Key(data=blob).asbytes()==blob
    from keystone import Ks,KS_ARCH_ARM,KS_MODE_THUMB
    from capstone import Cs,CS_ARCH_ARM,CS_MODE_THUMB
    instruction=bytes(Ks(KS_ARCH_ARM,KS_MODE_THUMB).asm('bx lr')[0])
    assert next(Cs(CS_ARCH_ARM,CS_MODE_THUMB).disasm(instruction,0)).mnemonic=='bx'
    from desktopapp import trustworker
    with tempfile.TemporaryDirectory(prefix='a7c2-trust-smoke-') as temporary:
        folder=Path(temporary)
        for mode in (0,2):
            data=bytes(16384) if mode else b''
            compiled=trustworker.build(folder/str(mode),mode,512,16384,data,data)
            assert compiled.read_bytes()[:4]==b'\x7fELF' and compiled.stat().st_size<=65536
    for name in ('desktopapp.cameraapi','desktopapp.cameraoperations','desktopapp.trustinstall',
                 'desktopapp.sshupdates','desktopapp.usbrecovery','desktopapp.usbsettings',
                 'desktopapp.actions.sound','desktopapp.actions.look_compiler'):
        importlib.import_module(name)
    audio_conversion=check_audio_conversion()
    dcp_conversion=check_dcp_conversion(selected)
    from looktool.measuredmodel import Response
    model=Response(ROOT/'calibration/a7c2-2.01.virtual.npz')
    return dict(camera_io=False,
                look_identity=look_identity,look_editor_eighteen_slots='passed',
                profile_library_directory=str(library),profile_library_count=len(profiles),
                bundled_six_looks=list(presets.NAMES),project_imports='passed',
                native_cross_compile='passed',
                native_assembler_disassembler='passed',password_ssh_dependencies='passed',
                audio_conversion=audio_conversion,standalone_dcp_conversion=dcp_conversion,
                measured_response='loaded')
